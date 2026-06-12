import socket

def grab_banner(target, port):

    try:
        sock = socket.socket()
        sock.settimeout(3)

        sock.connect((target, port))

        try:
            banner = sock.recv(1024).decode(errors="ignore")

            if banner:
                print("\nBanner:")
                print(banner)
            else:
                print("Connected but no banner received.")

        except:
            print("No banner available.")

        sock.close()

    except Exception as e:
        print("Connection Failed:", e)