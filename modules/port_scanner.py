import socket

def scan_range(target, start_port, end_port):

    print(f"\nScanning {target}...\n")

    for port in range(start_port, end_port + 1):

        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)

            result = sock.connect_ex((target, port))

            if result == 0:
                print(f"[OPEN] Port {port}")

            sock.close()

        except:
            pass

    print("\nScan Completed.")