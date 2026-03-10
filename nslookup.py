from __future__ import annotations

import socket
import ipaddress

# Main function for NSLookup functionality. Prompts user for hostname or IP and performs forward or reverse DNS lookup using socket library
def run_nslookup() -> None:
    print("\n-------------- NSLookup ---------------")

    while True:
        target = input("Enter hostname or IP address: ").strip()

        if target == "":
            print("Input cannot be blank.")
            continue

        break

    # Determine if input is IP or hostname
    try:
        ipaddress.IPv4Address(target)
        is_ip = True
    except ipaddress.AddressValueError:
        is_ip = False

    try:
        if is_ip:
            # Reverse lookup: IP -> hostname
            hostname, aliaslist, ipaddrlist = socket.gethostbyaddr(target)

            print("\nReverse DNS lookup result:")
            print(f"IP Address: {target}")
            print(f"Hostname: {hostname}")

            if aliaslist:
                print(f"Aliases: {', '.join(aliaslist)}")

        else:
            # Forward lookup: hostname -> IP addresses
            results = socket.getaddrinfo(target, None)

            # Extract unique IP addresses
            ips = set()
            for result in results:
                ip = result[4][0]
                ips.add(ip)

            print("\nForward DNS lookup result:")
            print(f"Hostname: {target}")
            print("IP Addresses:")

            for ip in sorted(ips):
                print(f"    {ip}")

    except socket.herror:
        print("No reverse DNS record found.")

    except socket.gaierror:
        print("Could not resolve hostname.")

    input("\nPress Enter to return to main menu...")