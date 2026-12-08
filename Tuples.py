# a=(12,33,45,56,6756)
# print(type(a))
# print(a)

# a=list(a)
# print(type(a))
# a.insert(2,23)
# print(a)

# user={"name":"Dimalu","id":"1000","salary":"10000"}
# print(user.keys())

# user={"name":"Dimalu","id":"1000","salary":"100000"}
# for i in user.keys():
#     print(i)

user={"name":"Dimalu","id":"1000","salary":"100000"}
for key,value in user.items():
    print(key,value)