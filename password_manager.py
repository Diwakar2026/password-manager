import json
import os
import argparse
from cryptography.fernet import Fernet


DATA_FILE = "passwords.json"
KEY_FILE = "secret.key"


def generate_key():
    """
    Generate encryption key if it doesn't exist.
    """

    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()

        with open(KEY_FILE, "wb") as key_file:
            key_file.write(key)

        print("Encryption key generated.")


def load_key():
    with open(KEY_FILE, "rb") as key_file:
        return key_file.read()


generate_key()
cipher = Fernet(load_key())


def load_passwords():
    if not os.path.exists(DATA_FILE):
        return {}

    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)

    except json.JSONDecodeError:
        print("Error reading password file.")
        return {}


def save_passwords(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


def encrypt_password(password):
    return cipher.encrypt(password.encode()).decode()


def decrypt_password(encrypted_password):
    return cipher.decrypt(encrypted_password.encode()).decode()


def add_password(service, username, password):
    data = load_passwords()

    encrypted_password = encrypt_password(password)

    data[service] = {
        "username": username,
        "password": encrypted_password
    }

    save_passwords(data)

    print(f"Password saved for {service}.")


def retrieve_password(service):
    data = load_passwords()

    if service not in data:
        print("Service not found.")
        return

    username = data[service]["username"]
    encrypted_password = data[service]["password"]

    decrypted_password = decrypt_password(encrypted_password)

    print("\nStored Credentials")
    print("-------------------")
    print(f"Service : {service}")
    print(f"Username: {username}")
    print(f"Password: {decrypted_password}")


def delete_password(service):
    data = load_passwords()

    if service not in data:
        print("Service not found.")
        return

    del data[service]

    save_passwords(data)

    print(f"{service} removed successfully.")


def list_services():
    data = load_passwords()

    if not data:
        print("No saved services found.")
        return

    print("\nSaved Services")
    print("-------------------")

    for service in data:
        print(service)


def main():
    parser = argparse.ArgumentParser(
        description="Simple command-line password manager"
    )

    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("service")
    add_parser.add_argument("username")
    add_parser.add_argument("password")

    get_parser = subparsers.add_parser("get")
    get_parser.add_argument("service")

    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("service")

    subparsers.add_parser("list")

    args = parser.parse_args()

    if args.command == "add":
        add_password(args.service, args.username, args.password)

    elif args.command == "get":
        retrieve_password(args.service)

    elif args.command == "delete":
        delete_password(args.service)

    elif args.command == "list":
        list_services()

    else:
        parser.print_help()


if __name__ == "__main__":
    main()