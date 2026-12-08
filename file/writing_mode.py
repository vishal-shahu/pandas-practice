# file = open("vishal.txt", "w")
# file.write("a new line added ")
# file.close()

file = open("file/vishal.txt", "w")
file.writelines(["line number 1\n", "line 2\n", "line number 3\n", "line number 4\n"])
file.close()
