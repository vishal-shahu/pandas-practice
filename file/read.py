# file = open("function.txt", "r")
# content = file.read(12)
# print(content)
# file.close()

# with open("function.txt", "r") as file:
#     print(file.read())

# with open("function.txt", "r") as file:
#     print(file.readline(20))


# file = open("function.txt", "r")
# for i in range(7):
#     print(file.readline())
# file.close()

with open("function.txt", "r") as file:
    for i in file:
        print(i, end="")
