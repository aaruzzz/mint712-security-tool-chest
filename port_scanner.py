from __future__ import annotations

import ipaddress
import queue
import socket
import threading

from utils import build_ip_list, build_port_list

# Used 5 threads
THREADS = 5
TIMEOUT_SECONDS = 0.5

# Helper function to check if TCP port is open on given IP address
def is_port_open(ip: str, port: int) -> bool:
    # Try TCP connect. If succeess then port is open
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(TIMEOUT_SECONDS)
            return s.connect_ex((ip, port)) == 0
    except OSError:
        return False

# Main function called from main.py when user selects menu option #1
def run_port_scanner() -> None:
    print("\n------------- Port Scanner --------------")

    # Prompt for IP range and port range
    start_ip = input("Enter starting IP address: ").strip()
    if start_ip == "":
        print("\nStarting IP cannot be blank.")
        return

    end_ip = input("Enter ending IP address (leave blank for single IP): ").strip()

    start_port = input("Enter starting TCP port (0 for all ports): ").strip()
    if start_port == "":
        print("\nStarting port cannot be blank.")
        return

    # If user selects all ports, show warning
    if start_port.strip() == "0":
        print("\nWARNING: You selected ALL ports (1–65535). This may take a long time.")
        confirm = input("Continue? (y/n): ").strip().lower()
        if confirm != "y":
            print("\nScan cancelled.")
            input("\nPress Enter to return to main menu...")
            return
        end_port = ""
    else:
        end_port = input("Enter ending TCP port (leave blank for single port): ").strip()

    # Build IP list and port list
    try:
        ips = build_ip_list(start_ip, end_ip)
        ports = build_port_list(start_port, end_port)
    except Exception as e:
        print(f"\nInput error: {e}")
        return

    # Each task is one (ip, port) test
    tasks: queue.Queue[tuple[str, int]] = queue.Queue()
    for ip in ips:
        for port in ports:
            tasks.put((ip, port))

    # Store the open ports for sorting and displaying at the end
    # Done to avoid printing from multiple threads as output was not ordered when printed directly from worker threads
    open_results: list[tuple[str, int]] = []
    lock = threading.Lock()

    # Worker thread function to process tasks from the queue
    def worker() -> None:
        while True:
            try:
                ip, port = tasks.get_nowait()
            except queue.Empty:
                return

            if is_port_open(ip, port):
                with lock:
                    open_results.append((ip, port))

            tasks.task_done()

    # Start exactly 5 threads to process the queue
    thread_list: list[threading.Thread] = []
    for _ in range(THREADS):
        t = threading.Thread(target=worker, daemon=True)
        t.start()
        thread_list.append(t)

    # Wait until all tasks are done
    tasks.join()

    # Print results sorted by IP then port showing only open ports
    if open_results:
        print("\n\n---------------- RESULT ------------------")

        # Sort by IP then port
        open_results.sort(key=lambda x: (int(ipaddress.IPv4Address(x[0])), x[1]))

        # Print only open ports
        for ip, port in open_results:
            print(f"IP Address: {ip}, Port {port} is open")
        
        print("------------------------------------------")
    else:
        print("\n\n---------------- RESULT ------------------")
        print("No open ports found.")
        print("------------------------------------------")
    
    input("\nPress Enter to return to main menu...")
