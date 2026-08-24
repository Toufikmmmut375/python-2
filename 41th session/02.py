file_path = "C:/Users/TOUFIK/Desktop/cube.txt"


try:
    with open(file_path , "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("file not found")        

    