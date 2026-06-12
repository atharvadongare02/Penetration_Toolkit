VALID_USERNAME = "admin"
VALID_PASSWORD = "password123"

def test_login():

    username = input("Username: ")
    password = input("Password: ")

    if username == VALID_USERNAME and password == VALID_PASSWORD:
        print("\nLogin Successful")
    else:
        print("\nLogin Failed")