# we also have the capability of setting an absolute file path , we want to output my file to desktop 

txt_data = " i like pizzazzzzz"

file_path = "C:\\Users\\TOUFIK\\Desktop\\output.txt"

with open(file_path , "w") as file:
    file.write(txt_data)
    print("done")