from port_scanner import run_port_scanner
from udp_ping import run_udp_ping
from traceroute_icmp import run_icmp_traceroute
from nslookup import run_nslookup
from whois_lookup import run_whois_lookup
from dns_lookup import run_dns_lookup

# Main menu and program entry point. Calls other modules based on user selection.
def print_menu():
    print("\n\n--------- Aarush's IT Tool Chest ---------")
    print("--------------- Main Menu ----------------")
    print("1) Port Scanner")
    print("2) UDP Ping")
    print("3) ICMP Traceroute")
    print("4) NSLookup")
    print("5) WHOIS")
    print("6) DNS Lookup")
    print("7) Under Development")
    print("0) Exit")

# Main program loop
def main():
    while True:
        print_menu()
        choice = input("Select an option: ").strip()

        if choice == "1":
            print("\n/////Initializing Port Scanner\\\\\\\\\\")
            run_port_scanner()
        elif choice == "2":
            print("\n/////Initializing UDP Ping\\\\\\\\\\")
            run_udp_ping()
        elif choice == "3":
            print("\n/////Initializing ICMP Traceroute\\\\\\\\\\")
            run_icmp_traceroute()
        elif choice == "4":
            print("\n/////Initializing NSLookup\\\\\\\\\\")
            run_nslookup()
        elif choice == "5":
            print("\n/////Initializing WHOIS\\\\\\\\\\")
            run_whois_lookup()
        elif choice == "6":
            print("\n/////Initializing DNS Lookup\\\\\\\\\\")
            run_dns_lookup()
        elif choice == "7":
            print("Under Development. Returning to main menu...")
        elif choice == "0":
            print("\nExiting program.\n\n")
            break
        else:
            print("Invalid selection. Please choose between 0-6.")

# Entry point for the program
if __name__ == "__main__":
    main()