import socket

try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(2)
    sock.connect(("google.com", 443))  # 443 is secure [HTTPS] port
    print("Connection successful")
except socket.error:
    print("Connection failed")
