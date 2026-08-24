# jason file is made of key values pair
import json
employee = {
             "name" : "spongebob",
             "age"  :  30,
             "job"  : "cook"
             }
file_path ="C:\\Users\\TOUFIK\\Desktop\\nobita.json"

with open(file_path , "w") as file:
    json.dump(employee , file , indent= 4 )      # .dump() converts dictionaries to json string / 2 arguments  / indent=4 means 4 spaces
    print("json file is printed")