carts = []
prices = []
total = 0
while True :
  cart = input("Enter the product required p for payout : ")
  if cart != "p" :
   price = float(input("Enter the price of the product : "))
   carts.append(cart)
   prices.append(price)
   total += price
  else :
   break

print(f"you cart contains {carts} ")
print(total)