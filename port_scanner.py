import socket
import sys
from datetime import datetime

# Input target dari terminal
if len(sys.argv) == 2:
    target = socket.gethostbyname(sys.argv[1])
else:
    print("Cara pakai: python3 port_scanner.py <hostname>")
    sys.exit()

print("-" * 50)
print(f"Scanning Target: {target}")
print(f"Scanning started at: {str(datetime.now())}")
print("-" * 50)

try:
    # Scan port yang paling umum (Common Ports)
    common_ports = [21, 22, 23, 25, 53, 80, 110, 443, 3306, 8080]
    
    for port in common_ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(0.5)
        
        result = s.connect_ex((target, port))
        if result == 0:
            print(f"Port {port}: OPEN")
        s.close()

except KeyboardInterrupt:
    print("\nBerhenti.")
    sys.exit()
