from modules.port_scanner import scan_range
from modules.banner_grabber import grab_banner
from modules.hash_generator import generate_hash
from modules.auth_tester import test_login
from modules.brute_forcer import brute_force


def menu():

    while True:

        print("\n")
        print("=" * 50)
        print(" MODULAR PENETRATION TESTING TOOLKIT ")
        print("=" * 50)

        print("1. Port Scanner")
        print("2. Banner Grabber")
        print("3. Hash Generator")
        print("4. Authentication Tester")
        print("5. Dictionary Brute Force Simulator")
        print("6. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":

            target = input("Target IP/Host: ")
            start = int(input("Start Port: "))
            end = int(input("End Port: "))

            scan_range(target, start, end)

        elif choice == "2":

            target = input("Target IP/Host: ")
            port = int(input("Port: "))

            grab_banner(target, port)

        elif choice == "3":

            text = input("Enter Text: ")

            generate_hash(text)

        elif choice == "4":

            test_login()

        elif choice == "5":

            brute_force()

        elif choice == "6":

            print("\nExiting Toolkit...")
            break

        else:

            print("Invalid Choice")


if __name__ == "__main__":
    menu()