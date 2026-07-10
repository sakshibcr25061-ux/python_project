import os

 
# specific the directory you want 
directory_path ='/new folder' # Yahan apni directory ka path likho


# list all files and directories inthe specified path 
contents = os.listdir(directory_path)


# print each file and directory name
print("Contents of the directory:")
for item in contents:
    print(item)