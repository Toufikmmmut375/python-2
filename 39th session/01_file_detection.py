# what if the .txt file is not next to the python file and is inside a folder

import os

#file_path = "test.txt"
file_path = "stuff/test.txt"   # folder's name / file'name
if os.path.exists(file_path):
    print("your file location exists ")

else :
    print("your file location does'nt exists")    


# since the .txt file is inside a folder its says it does'nt exist


# so for relative file path we also have to add the name of the folder the .txt file is in "stuff/test.txt"
# now the file exists

# when working with relative file path we need to open the folder and find our file