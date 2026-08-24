# file handling
import os # os module- operaing system module


file_path = "test.txt"  # assign a variable to file path  / passing the string of the file name as an argument

# for detection we can either use absolute or relative file path

# relative file path - use need only file name , including the exetention


# to check if the file exixt - 
if os.path.exists(file_path):  # access the os , path , prebuild function exists(argument) ,  give a boolean value if the file exists
    print(f"the location '{file_path}' exists")

else:
    print("that location does not exist")    

# this is relative file path