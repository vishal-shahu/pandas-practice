# 

# a={12,23,45,4,98}
# b={4,77,65,12,44}
# c=a.intersection(b)
# print(c)

a={12,23,45,4,98}
b={4,77,65,12,44}
c=a.union(b)
print(c)

d=sorted(c,reverse=True)
print(d)