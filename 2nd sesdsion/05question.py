#Shopping Cart 
item = input("enter the product")
quantity = int(input("select the no of quantity"))
price = float(input("what's your price"))
total = price * quantity
print(f"you have ordered {quantity} x {item} in total")
print(f"your total is : {total}rs")