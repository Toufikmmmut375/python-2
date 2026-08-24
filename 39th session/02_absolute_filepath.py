import os 

file_path = "C:/Users/TOUFIK/Desktop/python.txt"  # \\ lagao OR /

if os.path.exists(file_path):
    print("exists")

else:
    print("does not exist")    

# now if want to know if that file is a file only or a directory(folder)