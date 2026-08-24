carts = []
prices = []
total = 0
while True :
  cart = input("Enter the product required p for payout : ")
  if cart == "p" :
    break
  else :
   price = float(input("Enter the price of the product : "))
   carts.append(cart)
   prices.append(price)
   total += price

print("-----YOUR CART-----")
for cart in carts :
  print(cart)
print("--------------")  

print(f"your total is {total}")

