a = int(input("Enter first number:"))
b = int(input("Enter second number:"))

try:
    print(a / b)
except:
    print("can't divide by zero")
else:
    print(a / b)
