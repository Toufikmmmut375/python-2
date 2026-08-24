names = ["spongebob" , "patrik" , "pitbull"]
ages = [30,35,50]



data = list(zip(names,ages)) 
"""data = dict(zip(names,ages)) 
data = set(zip(names,ages)) 
data = tuple(zip(names,ages)) """


# print(data)

# when we loop through the object we can unpack it


for name,age in data:
    print(f"{name} is {age} years old")