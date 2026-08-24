# .csv --> comma sperated values

import csv

employees = [
              ["name,age,job"] ,
              ["spongebob",30,"cook"] , 
              ["root" , 37 , "cricketer"] , 
              ["islam" , 31 , "fighter"]
              ]

# list ke andar list

file_path = "C:\\Users\\TOUFIK\\Desktop\\nobita.csv"

with open(file_path , "w") as file:
    writer = csv.writer(file)
    print("csv file is created")
# writer = acceses the csv module and use the writer method
# write is an onject providing data to csv file

# file has been created but data is not present

# for that we have to iterate