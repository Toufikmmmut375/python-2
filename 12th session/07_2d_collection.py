fruits =    ["apple","banana","orange","pineapple"]
vegitable = ["cauliflower","capcicum","potatoe"]
meat =      ["fish","chiken","prawns"]

growceries = [fruits,vegitable,meat] # 2d list 

# TO CHANGE A LIST -
fruits[0] = "kiwi"
print(fruits)

# TO CHANGE A 2D LIST
print(growceries[0]) # here 0 index is fruits
print(growceries[1]) # here 1 index is vegetable
print(growceries[2]) # here 2 index is meat

# unlike in list -
meat[0] # means here is fish 
# but in 2d list it gives the whole list 

# SO TO ACCESS ORANGE FROM GROCERIES
print(growceries[0][2])
