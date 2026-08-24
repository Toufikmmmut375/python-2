# ANOTHER WAY TO REPRESENT 2-D LIST IS BY ENCLOSING EVERY LIST BY [] AND ,
groceries = [["apple","banana","orange"],
             ["tomato","potato"],
             ["fish","chiken","prawns"]]

# SINGLE FOR LOOP TO ITERATE OVER ROWS
for collection in groceries:
  print(collection)

# TO ITERATE OVER EACH ELEMENTS OF THE ROWS - (USING NESTED LOOP)

for collection in groceries:
  for food in collection:
    #print(food)  - to print in row system

    # to make every thing in one line
    print(food, end = " ")

  print() # for a row wise element printing


  # SAME CAN BE DONE FOR TUPLES AND SETS
  # also we can make tuple made of sets --> ({})