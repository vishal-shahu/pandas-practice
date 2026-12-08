num1=int(input("enter first number:"))
num2=int(input("enter second number:"))
print("1) is for addition")
print("2) is for subtraction")
print("3) is for multiplication")
print("4) is for division")
print("5) is for modulus")

choice=int(input("Enter your choice:"))

def add(num1,num2):
    print("Addition is :",num1+num2)
def sub(num1,num2):
    print("Subtraction is :",num1-num2)
def mul(num1,num2):
    print("Multiplication is :",num1*num2)
def div(num1,num2):
    print("Division is :",num1/num2)
def mod(num1,num2):
    print("Modulus is :",num1%num2)


if choice==1:
    add(num1,num2)
elif choice==2:
    sub(num1,num2)
elif choice ==3:
    mul(num1,num2)
elif choice==4:
    div(num1,num2) 

elif choice==5:
    div(num1,num2) 

else:
    print("Invalide choice")
