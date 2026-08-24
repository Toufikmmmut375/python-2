data_text = " i love pizzzaaaa"
file_path = "C:\\Users\\TOUFIK\\Desktop\\output.txt"

try:
    with open(file_path , "x") as file:
        file.write(data_text)
        print("done")

except FileExistsError:
    print("file already exists")

