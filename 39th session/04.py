import os 

file_path = "C:/Users/TOUFIK/Desktop"  # \\ lagao OR /

if os.path.exists(file_path):
    print("exists")

if os.path.isfile(file_path):
    print("indeed its a file")    

elif os.path.isdir(file_path):
    print("this is a directory")

else:
    print("does not exist")  