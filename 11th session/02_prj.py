row = int(input("Enter the number of rows : "))
columns = int(input("Enter the number of columns : "))
symbol = input("Enter the symbol : ")
for x in range(row):
    for y in range(columns):
        print(symbol , end = "") # instead we can do print("*" , end ="")
 
    print()      