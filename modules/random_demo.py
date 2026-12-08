import random

print(random.randint(1,100))
print(random.randrange(5,800))

a=[12,45,65,87,56]
random.shuffle(a)
print(a)

chars="1234567890qwertyuiopasdfghjkl"
print(random.choice("1234567890qwertyuiopasdfghjkl"))
