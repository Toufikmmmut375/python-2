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

with open(file_path , "w" , newline= "") as file:
    writer = csv.writer(file)
    for row in employees:
        writer.writerow(row)
    print("csv file is created")