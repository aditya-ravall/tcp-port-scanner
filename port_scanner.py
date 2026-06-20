import socket

target = input("Enter IP or Domain: ")

print(f"\nScanning {target}...\n")

ports = [21,22,23,25,53,80,110,135,139,143,443,445,3389]

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((target, port))

    if result == 0:
        print(f"[OPEN] Port {port}")

    s.close()

print("\nScan Completed.")