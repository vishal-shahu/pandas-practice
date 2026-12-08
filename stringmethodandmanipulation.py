name="root admin user ROOT USER"
print(len(name))
print(len("admin"))
print(name.upper())
print(name.lower())
print(name.capitalize())
print(name.title())
print(name.replace("root","shoot"))
print(name)
replace=name.replace("root","vish")
print(replace)

url="https://google.com"
print(url)
print(url[8:]) #We did slcing here , mean we remove the https:// by counting the number of length this word contain from h to / which is 8
print(url[:-4]) #we skipped 4 characters form the right 
print(url[8:-4])

name="root user root admin"
print(name.count("root")) #how time word root use in the sentence 

name=" root user root admin root "
print("length of the string before applying the string func",len(name))
name=name.strip()
print("len of the string after applying the string func",len(name))#strip func reduces the gap from first and last word in the string 
name1=name.rstrip()
print(len(name1))
name2=name.lstrip()
print(len(name2))