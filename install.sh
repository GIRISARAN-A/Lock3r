#!/bin/bash

echo "[+] Installing Secure CLI Locker"

chmod +x lock3r.py
sudo ln -s $(pwd)/lock3r.py /usr/local/bin/lock3r

echo "[+] Installed successfully"
echo "Usage: lock3r lock <folder>"
