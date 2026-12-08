# import uuid
# mac = uuid.getnode()
# mac_address = ":".join(f"{(mac >> ele) & 0xff:02X}" for ele in range(40, -1, -8))

# print("MAC Address:", mac_address)

import random

# 02:2E:AB:FF:AA:9A


def save(mac):
    with open("macaddress.txt", "a") as file:
        file.write(mac + "\n")


def mac_gen():
    macaddr = " "
    count = 0
    charset = "0123456789ABCDEF"
    for i in range(1, 12 + 1):
        count = count + 1
        macaddr += random.choice(charset)
        if count == 2:
            macaddr = macaddr + "-"
            count = 0
    return macaddr


for i in range(1, 20 + 1):
    mac = mac_gen()
    print(mac[:-1].upper())
