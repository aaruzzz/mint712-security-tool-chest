from __future__ import annotations

import socket

# TODO:
# Implement DNS query packet builder
# Send query to DNS server (8.8.8.8)
# Parse DNS response
# Extract record types A, AAAA, MX, NS, TXT

def run_dns_lookup() -> None:
    print("\n------------- DNS Lookup --------------")

    domain = input("Enter domain name: ").strip()

    if domain == "":
        print("Domain cannot be blank.")
        return

    print("\nDNS Lookup feature is currently under development.")
    print("Future versions will support querying DNS records such as A, AAAA, MX, NS and TXT.")

    input("\nPress Enter to return to main menu...")