# lock3r - A Locker for Folder

![Lock3r Demo](images/demo.jpg)

## Description
> lock3r is a Linux command-line tool to lock folders using password protection.  
> It hides files, enforces permissions, and logs failed access attempts.

**Audience:**
- Linux users
- Penetration testers
- Cybersecurity learners

**Language:** Python (CLI)  
**OS:** Linux (Kali / Ubuntu / Arch)

---

## Features
- Password-protected folders
- Hidden file names
- Permission hardening
- Access attempt logging

---

## Clone Repository
```bash
git clone https://github.com/GIRISARAN-A/Lock3r.git
```

```bash
cd Lock3r
```

---

## Installation
```bash
chmod +x install.sh
```

```bash
./install.sh
```

---

## Usage
```bash
lock3r lock secret_folder
```

```bash
lock3r unlock secret_folder
```

> ⚠️ **Note:** Use the **same password** for all folders to avoid losing access.

---

## License
MIT License
