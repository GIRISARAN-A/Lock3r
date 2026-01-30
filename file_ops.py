import os
from auth import set_password, verify_password
from logger import log_attempt


def hide_folder(folder):
    folder = os.path.expanduser(folder)
    folder = os.path.abspath(folder)

    base = os.path.basename(folder)
    parent = os.path.dirname(folder)

    if base.startswith("."):
        return folder

    hidden = os.path.join(parent, "." + base)
    os.rename(folder, hidden)
    return hidden

def unhide_folder(folder):
    folder = os.path.expanduser(folder)
    folder = os.path.abspath(folder)

    parent = os.path.dirname(folder)
    base = os.path.basename(folder)

    if not base.startswith("."):
        return folder

    visible = os.path.join(parent, base[1:])
    os.rename(folder, visible)
    return visible


def lock_folder(folder):
    if not os.path.isdir(folder):
        print("Folder not found")
        return

    # Hide entire folder
    folder = hide_folder(folder)

    if not set_password(folder):
        return

    # Hide files inside (extra stealth)
    for root, dirs, files in os.walk(folder):
        for name in files:
            if name.startswith("."):
                continue
            os.rename(
                os.path.join(root, name),
                os.path.join(root, "." + name)
            )

    # Remove all permissions
    os.system(f"chmod -R 000 {folder}")
    print("[+] Folder locked successfully")


def restore_permissions(folder):
    """
    Directories: 755
    Files: 644 (NO execute permission)
    """
    for root, dirs, files in os.walk(folder):
        for d in dirs:
            os.chmod(os.path.join(root, d), 0o755)
        for f in files:
            os.chmod(os.path.join(root, f), 0o644)


def unlock_folder(folder):
    # Locked folder will be hidden
    folder = os.path.abspath(os.path.expanduser(folder))
    parent = os.path.dirname(folder)
    base = os.path.basename(folder)

    hidden_folder = os.path.join(parent, "." + base) if not base.startswith(".") else folder

    if not os.path.isdir(hidden_folder):
        print("[!] Locked folder not found")
        return

    folder = hidden_folder

    # Temporary permission to access password file
    os.chmod(folder, 0o700)

    pass_file = os.path.join(folder, ".locker_pass")
    if not os.path.exists(pass_file):
        print("[!] Locker password file missing")
        return

    if not verify_password(folder):
        print("Wrong password")
        log_attempt(folder, "FAILED")
        os.system(f"chmod -R 000 {folder}")
        return

    # Restore safe permissions
    restore_permissions(folder)

    # Unhide files
    for root, dirs, files in os.walk(folder):
        for name in files:
            if name.startswith(".") and name not in [".locker_pass", "locker.log"]:
                os.rename(
                    os.path.join(root, name),
                    os.path.join(root, name[1:])
                )

    # Unhide folder itself
    folder = unhide_folder(folder)

    print("[+] Folder unlocked successfully")
    log_attempt(folder, "SUCCESS")
