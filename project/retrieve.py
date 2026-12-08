# import socket
# try:
#     ip = socket.gethostbyname("x.com")
#     print(ip)
# except socket.gaierror:
#     print("please provide a valid domain name ")

import socket
import time

try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(3)
    sock.connect(("google.com", 443))
    print("You are Online")
except socket.error:
    time.sleep(1)
    print("You are offline")
finally:
    sock.close()
