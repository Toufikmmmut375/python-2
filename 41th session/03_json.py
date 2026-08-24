import json

file_path = "C:/Users/TOUFIK/Desktop/nobita.json"

with open(file_path,"r") as file:
    content = json.load(file)
    print(content["name"])


    # L-70 phir se dekho