import random


def pass_gen(plen):
    password = " "
    charset = (
        "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+"
    )

    for i in range(1, plen + 1):
        password += random.choice(charset)
    return password


plen = int(input("Enter the password lenghth:"))

if plen < 8:
    print("Your password must be minimum 8 chars long")
    exit()

for i in range(1, 10 + 1):
    password = pass_gen(plen)
    print(password.upper())
