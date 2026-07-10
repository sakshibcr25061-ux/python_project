import os

directory_path ='/new folder' # Yahan apni directory ka path likho

contents = os.listdir(directory_path)

print("Contents of the directory:")
for item in contents:
    print(item)