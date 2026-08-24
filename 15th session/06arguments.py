def net_price(list_price , discount = 0 , tax = 1.1 ): # default values
    return list_price * (1 - discount) * (1 + tax)

print(net_price(500)) # now this is possible since baki arguments ki default value set hai
print(net_price(550,0.9,0)) # can change default value as well