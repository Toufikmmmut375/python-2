# python - (.txt , .json , .csv)

file_path = "C:/Users/TOUFIK/Desktop/cube.txt"
with open(file_path ,"r") as file :    # open() method has only two arguments - file path and mode  / the open function is going to return a file object --. which we will give a nick name as file
    content = file.read() # when we read our file it give us a long string which we will stored under a variable
    print(content)


