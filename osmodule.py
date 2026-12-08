# import os

# print(os.getcwd())#show current working directory

# print(os.listdir())#show all the files and direcotries in the current window directory

# import os

# os.mkdir("demo13")  # creating a new folder in the current working direcotory
# print("folder created successfully")

# import os

# if not os.path.exists("demo12"):
#     os.mkdir("demo12")
#     print("folder created successfully")
# else:
#     print("folder already exists")

# import os

# os.rmdir("demo13")
# print("folder deleted successfully")

import os

# os.remove("file/function.txt")  # delete a file from file folder name iniside it is deleting function.txt by putting slash so that pyton can know the file is inside the file folder
# print("file deleted successfully")

# os.rename("demo12", "demo13")
# print("folder renamed successfully")

# print(
#     os.path.exists(r"file/vishal.txt")
# )  # os.path.exists check the file is exist or not if it is exist it will return True otherwise false


print(
    # os.system("ls")
)  # windows os use dir while macos use ls instead of dir to show the files and directory in the current working directory
print(
    os.system("ps aux")
)  # this command will show all the process running in the background of your computer and it will show the process name, process id, and other details about the process
