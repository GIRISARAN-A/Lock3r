#!/usr/bin/env python3
import sys
from file_ops import lock_folder, unlock_folder

VERSION = "1.0.0"

def banner():
    print("""
  __            _   ___     
 |  |   ___ ___| |_|_  |___ 
 |  |__| . |  _| '_|_  |  _|
 |_____|___|___|_,_|___|_|   V1.0.0
""")

def help_menu():
    print("""
Secure CLI File Locker

USAGE:
   lock3r lock <folder>
   lock3r unlock <folder>

DESCRIPTION:
  lock <folder>
    - Hides the folder
    - Hides files inside the folder
    - Removes all permissions

  unlock <folder>
    - Asks for password
    - Restores safe permissions
    - Unhides files and folder

OPTIONS:
  -h, --help     Show this help message

EXAMPLES:
   lock3r lock secret
   lock3r unlock secret

WARNINGS:
  - Do NOT lock system folders
  - Do NOT lock folders you do not own
  
""")

def usage():
    print("Usage:")
    print("          ")
    print("   lock3r lock <folder>")
    print("   lock3r unlock <folder>")
    print("                         ")
    print("   Use -h or --help for more information")

if __name__ == "__main__":
    banner()

    # Help option
    if len(sys.argv) == 2 and sys.argv[1] in ("-h", "--help"):
        help_menu()
        sys.exit(0)

    # Version flag
    if len(sys.argv) == 2 and sys.argv[1] in ("-v", "--version"):
        print(f"lock3r version {VERSION}")
        sys.exit(0)

    if len(sys.argv) != 3:
        usage()
        sys.exit(1)

    action = sys.argv[1]
    folder = sys.argv[2]

    if action == "lock":
        lock_folder(folder)
    elif action == "unlock":
        unlock_folder(folder)
    else:
        usage()
