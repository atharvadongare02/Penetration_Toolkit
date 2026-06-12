import time

VALID_USERNAME = "admin"
VALID_PASSWORD = "password123"


def brute_force():

    username = input("Enter Username To Test: ")

    if username != VALID_USERNAME:
        print("User does not exist.")
        return

    try:

        with open("wordlist.txt", "r") as file:

            passwords = file.readlines()

        print("\nStarting Dictionary Attack Simulation...\n")

        start_time = time.time()

        attempts = 0

        for password in passwords:

            password = password.strip()

            attempts += 1

            print(f"Attempt {attempts}: {password}")

            if password == VALID_PASSWORD:

                end_time = time.time()

                print("\nPASSWORD FOUND!")
                print("Password :", password)
                print("Attempts :", attempts)
                print("Time Taken :", round(end_time - start_time, 2), "seconds")

                return

        print("\nPassword not found in wordlist.")

    except FileNotFoundError:

        print("wordlist.txt not found.")