# 🔍 Simple Port Scanner
A lightweight Python tool to identify open ports on a target hostname or IP address.

## 📖 How it Works
This script uses the `socket` library to attempt a **TCP 3-way handshake** with specific ports. If the connection is successful (`result == 0`), the port is identified as **OPEN**.

## 🚀 Features
- Fast scanning using adjustable timeouts.
- Resolves hostnames to IP addresses automatically.
- Scans common service ports (SSH, HTTP, HTTPS, Database, etc.).

## 💻 Usage
```bash
python3 port_scanner.py <target-ip-or-domain>
