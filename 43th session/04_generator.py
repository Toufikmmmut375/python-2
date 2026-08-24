# Now we are going to read a file using generator
# generally generator is used to read files when files are big 


def read_files(file_path):
    with open(file_path) as file:
        for line in file:
            yield line.strip()  # strip removes any unwanted characters from starting and end of a string


file_path = "C:\\Users\\TOUFIK\\Desktop\\vlsi.txt"
