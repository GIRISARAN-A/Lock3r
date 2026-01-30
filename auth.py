import hashlib
import getpass
import os

PASS_FILE = ".locker_pass"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def set_password(folder):
    password = getpass.getpass("Set password: ")
    confirm = getpass.getpass("Confirm password: ")

    if password != confirm:
        print("Passwords do not match")
        return False

    with open(os.path.join(folder, PASS_FILE), "w") as f:
        f.write(hash_password(password))
    return True

def verify_password(folder):
    password = getpass.getpass("Enter password: ")

    with open(os.path.join(folder, PASS_FILE), "r") as f:
        saved_hash = f.read()

    return saved_hash == hash_password(password)
