# Python writing files(.txt .json .csv)

txt_data = "i like pizza"   # some data we like to output

file_path = "output.txt"  # can be absolute OR relative file path  | this is relative file path


# TO CREATE A FILE :-
 

with open(file_path , "w") as file:   # with open(file=file_path , mode = "w")as file
    file.write(txt_data)
    print(f"text file '{file_path}' has been created")


# with -  is a statement use to wrap a block nof code to execute
#      -  if we open a file it will also close the file when we are done with it , dont need to manually close the file


# open()  - the open function will return a file object , the first parameter is file_path and 3nd parameter is 'mode' here it is "w" / "x" for write : x will write is the file does'nt exist / file_path
#         - "a" is for append the file
#         - "r" is for read

# when the open function return a file object we use 'as' keyword to name it as file