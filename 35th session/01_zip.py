# zip() --> combines multiple iterables (list,tuples,set,dict) into a single iterable
#       --> makes managing multiple indices easier

names = ["spongebob" , "patrik" , "pitbull"]
age = [30,35,50]

for i in range(len(names)):  # len --> tells us how many item are present inside it : here it is 3
    print(i)

for i in range(len(names[0])):  # here it is 8 
    print(i)