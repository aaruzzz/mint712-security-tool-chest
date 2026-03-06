# Small helper functions shared across modules

from __future__ import annotations
import ipaddress
import socket

# Build a list of IP addresses from start to end
# If end is blank then return only start
def build_ip_list(start_ip_str: str, end_ip_str: str) -> list[str]:
    start_ip = ipaddress.IPv4Address(start_ip_str)

    if end_ip_str.strip() == "":
        return [str(start_ip)]

    end_ip = ipaddress.IPv4Address(end_ip_str)

    if int(end_ip) < int(start_ip):
        raise ValueError("Ending IP must be >= starting IP.")

    ips: list[str] = []
    current = start_ip
    while int(current) <= int(end_ip):
        ips.append(str(current))
        current = ipaddress.IPv4Address(int(current) + 1)

    return ips

# Build a list of TCP ports from start to end
# If end is blank then return only start
def build_port_list(start_port_str: str, end_port_str: str) -> list[int]:
    start_port = int(start_port_str)

    if start_port == 0:
        return list(range(1, 65536))

    if start_port < 1 or start_port > 65535:
        raise ValueError("Start port must be 1..65535 or 0 for all ports.")

    if end_port_str.strip() == "":
        return [start_port]

    end_port = int(end_port_str)

    if end_port < 1 or end_port > 65535:
        raise ValueError("End port must be 1..65535.")

    if end_port < start_port:
        raise ValueError("End port must be >= start port.")

    return list(range(start_port, end_port + 1))

# Check if we can open a raw ICMP socket (admin/root required)
def has_raw_icmp_privileges() -> bool:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_ICMP)
        s.close()
        return True
    except PermissionError:
        return False

# Validate if string is a valid IPv4 address
def is_valid_ipv4(s: str) -> bool:
    try:
        ipaddress.IPv4Address(s)
        return True
    except ipaddress.AddressValueError:
        return False

# Resolve hostname to IPv4 or validate if input is already an IPv4 address
def resolve_to_ipv4(dest: str) -> str:
    try:
        ipaddress.IPv4Address(dest)
        return dest
    except ipaddress.AddressValueError:
        return socket.gethostbyname(dest)

# Compute checksum for ICMP packets, returns 16-bit checksum as an int
def checksum(data: bytes) -> int:
    if len(data) % 2 == 1:
        data += b"\x00"

    s = 0
    for i in range(0, len(data), 2):
        word = (data[i] << 8) + data[i + 1]
        s += word
        s = (s & 0xFFFF) + (s >> 16)

    return (~s) & 0xFFFF