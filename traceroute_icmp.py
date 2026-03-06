from __future__ import annotations

import socket
import os
import struct
import time

from utils import has_raw_icmp_privileges, resolve_to_ipv4, checksum

ICMP_ECHO_REQUEST = 8
ICMP_ECHO_REPLY = 0
ICMP_TIME_EXCEEDED = 11

DEFAULT_MAX_HOPS = 30
DEFAULT_TIMEOUT = 2

# Build ICMP Echo Request packet with given ident/seq and payload
def build_icmp_echo_request(ident: int, seq: int, payload: bytes) -> bytes:
    header = struct.pack("!BBHHH", ICMP_ECHO_REQUEST, 0, 0, ident, seq)
    chksum = checksum(header + payload)
    header = struct.pack("!BBHHH", ICMP_ECHO_REQUEST, 0, chksum, ident, seq)
    return header + payload

def _ipv4_header_len(raw: bytes) -> int:
    if len(raw) < 20:
        return 0
    return (raw[0] & 0x0F) * 4

# Extract TTL from raw IPv4 packet
# For echo reply, ICMP header starts after IPv4 header
def _match_echo_reply(raw_ip_packet: bytes, ident: int, seq: int) -> bool:
    ihl = _ipv4_header_len(raw_ip_packet)
    if ihl < 20 or len(raw_ip_packet) < ihl + 8:
        return False

    icmp_type = raw_ip_packet[ihl]
    if icmp_type != ICMP_ECHO_REPLY:
        return False

    # ICMP: type(1) code(1) cksum(2) ident(2) seq(2)
    r_ident, r_seq = struct.unpack("!HH", raw_ip_packet[ihl + 4:ihl + 8])
    return (r_ident == ident) and (r_seq == seq)

# Match ICMP Time Exceeded that quotes our Echo Request
# Time Exceeded contains outer IP header + ICMP header + quoted original IP header + quoted original payload (which includes our ident/seq)
def _match_time_exceeded(raw_ip_packet: bytes, ident: int, seq: int) -> bool:
    outer_ihl = _ipv4_header_len(raw_ip_packet)
    if outer_ihl < 20 or len(raw_ip_packet) < outer_ihl + 8:
        return False

    icmp_type = raw_ip_packet[outer_ihl]
    if icmp_type != ICMP_TIME_EXCEEDED:
        return False

    quoted_ip_start = outer_ihl + 8
    if len(raw_ip_packet) < quoted_ip_start + 20:
        return False

    quoted_ihl = (raw_ip_packet[quoted_ip_start] & 0x0F) * 4
    quoted_icmp_start = quoted_ip_start + quoted_ihl

    # Need quoted ICMP header (8 bytes) present
    if len(raw_ip_packet) < quoted_icmp_start + 8:
        return False

    quoted_type = raw_ip_packet[quoted_icmp_start]
    # We expect the quoted packet to be our Echo Request (type 8)
    if quoted_type != ICMP_ECHO_REQUEST:
        return False

    q_ident, q_seq = struct.unpack("!HH", raw_ip_packet[quoted_icmp_start + 4:quoted_icmp_start + 8])
    return (q_ident == ident) and (q_seq == seq)

# Send one ICMP Echo Request with TTL=ttl. Returns: (received, reply_ip, icmp_type, rtt_ms)
# received=True only if the ICMP reply matches our ident/seq
def probe_once(dest_ip: str, ttl: int, timeout: int, ident: int, seq: int) -> tuple[bool, str, int, int]:
    payload = b"Aarush Timalsina"
    packet = build_icmp_echo_request(ident, seq, payload)

    sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_ICMP)
    sock.settimeout(timeout)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_TTL, ttl)

    start = time.perf_counter()

    try:
        sock.sendto(packet, (dest_ip, 0))

        while True:
            raw, addr = sock.recvfrom(2048)
            reply_ip = addr[0]

            # Accept only packets that match our probe
            if _match_echo_reply(raw, ident, seq):
                rtt_ms = int((time.perf_counter() - start) * 1000)
                return True, reply_ip, ICMP_ECHO_REPLY, rtt_ms

            if _match_time_exceeded(raw, ident, seq):
                rtt_ms = int((time.perf_counter() - start) * 1000)
                return True, reply_ip, ICMP_TIME_EXCEEDED, rtt_ms

            # else: unrelated ICMP -> keep waiting until timeout

    except socket.timeout:
        return False, "*", -1, 0

    finally:
        sock.close()

# Main function called from main.py when user selects menu option #3
def run_icmp_traceroute() -> None:
    print("\n----------- ICMP Traceroute -----------")

    # Check for raw ICMP privileges before prompting for input
    if not has_raw_icmp_privileges():
        print("ERROR: ICMP Traceroute requires admin/root privileges.")
        print("On macOS/Linux: run with sudo. On Windows: run as Administrator.")
        input("\nPress Enter to return to main menu...")
        return

    # Prompt for destination and resolve to IPv4
    dest = input("Enter destination (IP or hostname): ").strip()
    if dest == "":
        print("Destination cannot be blank.")
        input("\nPress Enter to return to main menu...")
        return

    try:
        dest_ip = resolve_to_ipv4(dest)
    except Exception:
        print("Could not resolve destination.")
        input("\nPress Enter to return to main menu...")
        return

    ident = os.getpid() & 0xFFFF

    print(f"Traceroute to {dest} [{dest_ip}] over a maximum of {DEFAULT_MAX_HOPS} hops:\n")

    # Send probes with increasing TTL and print results until we get Echo Reply from destination or reach max hops
    for ttl in range(1, DEFAULT_MAX_HOPS + 1):
        received, reply_ip, icmp_type, rtt_ms = probe_once(dest_ip, ttl, DEFAULT_TIMEOUT, ident, ttl)

        if not received:
            print(f"{ttl}\t*\tRequest timed out.")
            continue

        print(f"{ttl}\t{reply_ip}\t{rtt_ms}ms")

        if icmp_type == ICMP_ECHO_REPLY or reply_ip == dest_ip:
            break

    input("\nPress Enter to return to main menu...")