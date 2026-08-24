names = ["spongebob" , "patrik" , "pitbull"]
ages = [30,35,50]

for i in range(len(names)): # 0,1,2
    name = names[i]
    age = ages[i]
    print(f"{name} is {age} years old")

# 1st :- name = spongebob , then
# 2nd :- name = patrik    , then
# 3rd :- name = pitbull   
# name = spongebob patrik pitbull

# 1st :- age = 30 , then
# 2nd :- age = 35 , then
# 3rd :- age = 50 
# age = 30 , 35 , 50

# to avoid thses multiple indices we can use zip()