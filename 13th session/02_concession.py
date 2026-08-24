foods = {"pizza":"299",
         "drinks":"99",
         "burgers":"159",
         "cakes":"249",
         "popcorns":"299",
         "fries":"139"}
shopping = []
total = 0 
print("-------MENU-------")
for key,value in foods.items():
 print(f"{key:10}: {value:} rs")
print("-------------------")

while True:
 cart = input("Enter the food items required : (q to quit)")
 if cart == "q":
  break
 elif foods.get(cart) is not None:
  shopping.append(cart)
print("------your cart-------")
for item in shopping:
    print(item)
print("--------------------")
for cart in shopping:
  total = total + int(foods.get(cart))  # get the value of the key of the cart from foods
print(f"the total : {total} rs") 
print("-------------------")