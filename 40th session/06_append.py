data_text = " i love pizzzaaaa"
file_path = "C:\\Users\\TOUFIK\\Desktop\\output.txt"

try:
    with open(file_path , "a") as file:
        file.write("\n" + data_text)
        print("done")

except FileExistsError:
    print("file already exists") 


# every time we run the code it append in a new line