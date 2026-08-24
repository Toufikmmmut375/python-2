# another use of generator expression is for reading files

file_path = "C:\\Users\\TOUFIK\\Desktop\\vlsi.txt"


with open(file_path) as file:
    lines = (line.strip for line in file)  # lines is an object : strip - this will remove any unnecessary white strips
    for line in lines:

        print(line)