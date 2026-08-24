text_data = "i am groot"
file_path = "C:\\Users\\TOUFIK\\Desktop\\groot.txt"
employees = ["tony , steve , thor , groot"]

with open(file_path , "w") as file:
    file.write(employees) # TypeError: write() argument must be str, not list
    print('done')