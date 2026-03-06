from port_scanner import run_port_scanner
from udp_ping import run_udp_ping
from traceroute_icmp import run_icmp_traceroute

# Main menu and program entry point. Calls other modules based on user selection.
def print_menu():
    print("\n\n--------- Aarush's IT Tool Chest ---------")
    print("--------------- Main Menu ----------------")
    print("1) Port Scanner")
    print("2) UDP Ping")
    print("3) ICMP Traceroute")
    print("4) Under Development")
    print("5) Under Development")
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
        elif choice == "4" or choice == "5":
            print("Under Development. Returning to main menu...")
        elif choice == "0":
            print("\nExiting program.\n\n")
            break
        else:
            print("Invalid selection. Please choose between 0-5.")

# Entry point for the program
if __name__ == "__main__":
    main()