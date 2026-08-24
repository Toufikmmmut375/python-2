# format specifiers          
price1 = 3.1212341323
price2 = -3223.1212341323                          
price3 = 023823.1212341323       

# round off 
print(f"the 1st price is {price1:.2f}")
print(f"the 2nd price is {price2:.2f}")
print(f"the 3rd price is {price3:.2f}")

# aloocating spaces
print(f"the 1st price is ${price1:50}")
print(f"the 2nd price is ${price2:20}")
print(f"the 3rd price is ${price3:100}")

# allocating zero pading
print(f"the 1st price is {price1:050}")
print(f"the 2nd price is {price2:010}")
print(f"the 3rd price is {price3:010}")

# left adjusting 
print(f"the 1st price is {price1:<10}")
print(f"the 2nd price is {price2:<10}")
print(f"the 3rd price is {price3:<10}")


# right adjusting
print(f"the 1st price is {price1:>100}")
print(f"the 2nd price is {price2:>100}")
print(f"the 3rd price is {price3:>100}")

# center align
print(f"the 1st price is {price1:^100}")
print(f"the 2nd price is {price2:^100}")
print(f"the 3rd price is {price3:^100}")

# + sign allocationo
print(f"the 1st price is {price1:+}")
print(f"the 2nd price is {price2:+}")
print(f"the 3rd price is {price3:+}")

# sign allocation
print(f"the 1st price is {price1: }")
print(f"the 2nd price is {price2: }")
print(f"the 3rd price is {price3: }")

# thousand allocations 
print(f"the 1st price is {price1:,}")
print(f"the 2nd price is {price2:,}")
print(f"the 3rd price is {price3:,}")

# mixing flags 
print(f"the 1st price is {price1:+,.2f}")
print(f"the 2nd price is {price2: ,.2f}")
print(f"the 3rd price is {price3:+,.2f}")