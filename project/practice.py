numbers = []

for num in range(1, 6):
    num = int(input("Enter a number:"))
    numbers.append(num)
print(numbers)

print("Even numbers are:")
even_numbers = []
for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)
print(even_numbers)

sum = 0
for num in even_numbers:
    sum += num
print("sum of even numbers is:", sum)
