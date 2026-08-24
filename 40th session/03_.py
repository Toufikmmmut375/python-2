# for different text data there are different modes as well - "w" , "r" , "x" 

#  "x" is the file_path's file already exist there shows an error / also used to write

data_text = " i love pizzzaaaa"
file_path = "C:\\Users\\TOUFIK\\Desktop\\output.txt"

with open(file_path , "x") as file:
    file.write(data_text)
    print("done")
# there is an error called 'FileExistsError'

# we can use - try except finally to avoid hinderanxe in code execution