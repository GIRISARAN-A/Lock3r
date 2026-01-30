import datetime
import os

LOG_FILE = ".locker.log"

def log_attempt(folder, status):
    with open(os.path.join(folder, LOG_FILE), "a") as f:
        f.write(f"{datetime.datetime.now()} : {status}\n")
