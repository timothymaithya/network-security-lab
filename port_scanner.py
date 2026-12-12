import socket
import sys

def scan_port(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    result = s.connect_ex((host, port))
    s.close()
    return result == 0

def scan_range(host, ports):
    print(f"Scanning {host}...")
    open_ports = []
    for port in ports:
        if scan_port(host, port):
            print(f"Port {port}: OPEN")
            open_ports.append(port)
        else:
            print(f"Port {port}: closed")
    return open_ports

if __name__ == "__main__":
    target = "127.0.0.1"
    common_ports = [21, 22, 23, 80, 443, 3306, 3389, 8080]
    open_ports = scan_range(target, common_ports)
    print(f"\nSummary: {len(open_ports)} open ports: {open_ports}")
    print("DEFENCE: Close unused ports, use firewall to block 21,23,3389 if not needed")
