from __future__ import annotations

import ipaddress
import socket

WHOIS_PORT = 43
BUFFER_SIZE = 4096
DEFAULT_TIMEOUT = 5

# Connect to WHOIS server on TCP port 43, send query and return response text
def query_whois_server(server: str, query: str) -> str:
    response = ""

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(DEFAULT_TIMEOUT)
        s.connect((server, WHOIS_PORT))

        # WHOIS query ends with CRLF
        s.sendall((query + "\r\n").encode("utf-8"))

        while True:
            data = s.recv(BUFFER_SIZE)
            if not data:
                break
            response += data.decode("utf-8", errors="ignore")

    return response

# Find the correct WHOIS server from IANA response
def extract_whois_server(response: str) -> str | None:
    for line in response.splitlines():
        if line.lower().startswith("whois:"):
            return line.split(":", 1)[1].strip()

    return None

# Main function called from main.py
def run_whois_lookup() -> None:
    print("\n---------------- WHOIS ----------------")

    while True:
        target = input("Enter domain name or IP address: ").strip()

        if target == "":
            print("Input cannot be blank.")
            continue

        break

    # Decide whether input is IP or domain
    try:
        ipaddress.IPv4Address(target)
        is_ip = True
    except ipaddress.AddressValueError:
        is_ip = False

    try:
        # First lookup: ask IANA where to go next
        iana_response = query_whois_server("whois.iana.org", target)

        whois_server = extract_whois_server(iana_response)

        # If no referral WHOIS server found, fall back to IANA response
        if not whois_server:
            print("\nWHOIS Result:\n")
            print(iana_response)
            input("\nPress Enter to return to main menu...")
            return

        # Second lookup: query the referred WHOIS server
        final_response = query_whois_server(whois_server, target)

        print(f"\nWHOIS server used: {whois_server}")
        print("\nWHOIS Result:\n")
        print(final_response)

    except socket.gaierror:
        print("Could not resolve WHOIS server.")
    except socket.timeout:
        print("WHOIS request timed out.")
    except OSError as e:
        print(f"Network error: {e}")

    input("\nPress Enter to return to main menu...")