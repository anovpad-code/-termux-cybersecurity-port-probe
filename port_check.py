import socket
import sys

host = "127.0.0.1"
ports = [int(p) for p in sys.argv[1:]] if len(sys.argv) > 1 else [80, 443, 8080, 8443]

print(f"[*] Target : {host} (local loopback)")
print("[*] Mode   : TCP Socket Connect Probe")
print("-" * 36)

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    try:
        res = s.connect_ex((host, port))
        state = "OPEN" if res == 0 else "CLOSED"
        print(f"PORT {port:<5} -> {state}")
    except socket.error as e:
        print(f"PORT {port:<5} -> ERROR ({e})")
    finally:
        s.close()
