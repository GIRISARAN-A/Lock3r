#!/bin/bash

echo "[+] Installing Secure CLI Locker"

# Make tool executable
chmod +x lock3r.py

# Detect OS: Termux or normal Linux
if [ -d "$HOME/.termux" ]; then
    BIN_DIR="$HOME/.local/bin"
    mkdir -p "$BIN_DIR"
else
    BIN_DIR="/usr/local/bin"
fi

# Create symlink
echo "[+] Linking to $BIN_DIR/lock3r"

if [ -e "$BIN_DIR/lock3r" ]; then
    echo "[!] Existing link found. Replacing..."
    rm -f "$BIN_DIR/lock3r"
fi

# Link with sudo if system-wide
if [ "$BIN_DIR" = "/usr/local/bin" ]; then
    sudo ln -s "$(pwd)/lock3r.py" "$BIN_DIR/lock3r"
else
    ln -s "$(pwd)/lock3r.py" "$BIN_DIR/lock3r"
fi

echo "[+] Installed successfully"
echo "Usage: lock3r lock <folder>"
