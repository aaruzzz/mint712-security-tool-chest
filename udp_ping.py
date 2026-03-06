from __future__ import annotations

import socket
import struct
import time

from utils import has_raw_icmp_privileges, is_valid_ipv4

PING_COUNT = 5
TIMEOUT_SECONDS = 1.0
PAYLOAD_SIZE = 56
NAME = "Aarush Timalsina"
DEFAULT_UDP_PORT = 33434

# Build 56 byte payload with name + padding
def _build_payload() -> bytes:
    base = NAME.encode("utf-8")
    if len(base) > PAYLOAD_SIZE:
        base = base[:PAYLOAD_SIZE]
    padding = b"X" * (PAYLOAD_SIZE - len(base))
    return base + padding

def _parse_ipv4_ttl(raw_ip_packet: bytes) -> int:
    if len(raw_ip_packet) < 20:
        return 0
    return raw_ip_packet[8]

# Match ICMP Type 3 Code 3 (Port Unreachable) that quotes our UDP header
def _icmp_matches_our_udp_probe(icmp_packet: bytes, expected_dst_port: int, expected_src_port: int) -> bool:
    if len(icmp_packet) < 56:
        return False

    outer_ihl = (icmp_packet[0] & 0x0F) * 4
    if len(icmp_packet) < outer_ihl + 8:
        return False

    icmp_start = outer_ihl
    icmp_type = icmp_packet[icmp_start]
    icmp_code = icmp_packet[icmp_start + 1]

    if not (icmp_type == 3 and icmp_code == 3):
        return False

    quoted_ip_start = icmp_start + 8
    if len(icmp_packet) < quoted_ip_start + 20:
        return False

    quoted_ihl = (icmp_packet[quoted_ip_start] & 0x0F) * 4
    quoted_udp_start = quoted_ip_start + quoted_ihl

    if len(icmp_packet) < quoted_udp_start + 8:
        return False

    quoted_src_port, quoted_dst_port = struct.unpack("!HH", icmp_packet[quoted_udp_start:quoted_udp_start + 4])
    return (quoted_src_port == expected_src_port) and (quoted_dst_port == expected_dst_port)

# Success if we receive an ICMP Port Unreachable that matches our UDP probe
# Returns: (success, rtt_ms, ttl)
def _udp_ping_once(target_ip: str, target_port: int, payload: bytes) -> tuple[bool, int, int]:
    udp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp_sock.bind(("", 0))
    src_port = udp_sock.getsockname()[1]

    icmp_sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_ICMP)
    icmp_sock.settimeout(TIMEOUT_SECONDS)

    start = time.perf_counter()

    try:
        udp_sock.sendto(payload, (target_ip, target_port))

        while True:
            raw_packet, _ = icmp_sock.recvfrom(2048)
            ttl = _parse_ipv4_ttl(raw_packet)
            if _icmp_matches_our_udp_probe(raw_packet, target_port, src_port):
                rtt_ms = int((time.perf_counter() - start) * 1000)
                return True, rtt_ms, ttl

    except socket.timeout:
        return False, 0, 0

    finally:
        udp_sock.close()
        icmp_sock.close()

# Main function called from main.py when user selects menu option #2
def run_udp_ping() -> None:
    print("\n--------------- UDP Ping ----------------")

    # UDP Ping requires admin/root privileges to listen for ICMP replies
    # Check this before prompting for input
    if not has_raw_icmp_privileges():
        print("ERROR: UDP Ping requires admin/root privileges to listen for ICMP replies.")
        print("On macOS/Linux: run with sudo. On Windows: run as Administrator.")
        input("\nPress Enter to return to main menu...")
        return

    # Validate that target IP input is non-blank and a valid IPv4 address
    while True:
        target_ip = input("Enter target IP address: ").strip()
        if target_ip == "":
            print("Target IP cannot be blank.")
            continue
        if not is_valid_ipv4(target_ip):
            print("Invalid IPv4 address. Try again.")
            continue
        break

    # If blank, use default port 33434 which is commonly used by traceroute
    while True:
        port_str = input(f"Enter UDP port (blank = {DEFAULT_UDP_PORT}): ").strip()
        if port_str == "":
            target_port = DEFAULT_UDP_PORT
            break
        try:
            target_port = int(port_str)
        except ValueError:
            print("Port must be a number.")
            continue
        if not (1 <= target_port <= 65535):
            print("Port must be between 1 and 65535.")
            continue
        break

    payload = _build_payload()

    print(f"\nPinging {target_ip} with {PAYLOAD_SIZE} bytes of data:")

    sent = PING_COUNT
    received = 0
    rtts: list[int] = []

    # Send PING_COUNT UDP probes and listen for ICMP Port Unreachable replies to determine success and measure RTT/TTL
    for _ in range(PING_COUNT):
        ok, rtt_ms, ttl = _udp_ping_once(target_ip, target_port, payload)
        if ok:
            received += 1
            rtts.append(rtt_ms)
            print(f"Reply from {target_ip}: bytes={PAYLOAD_SIZE} time={rtt_ms}ms TTL={ttl}")
        else:
            print("Request timed out.")

    lost = sent - received
    loss_pct = int((lost / sent) * 100)

    # Print summary statistics
    print(f"\nPing statistics for {target_ip}:")
    print(f"    Packets: Sent = {sent}, Received = {received}, Lost = {lost} ({loss_pct}% loss)")

    if received > 0:
        print("Approximate round trip times in milli-seconds:")
        print(f"    Minimum = {min(rtts)}ms, Maximum = {max(rtts)}ms, Average = {int(sum(rtts) / len(rtts))}ms")

    input("\nPress Enter to return to main menu...")