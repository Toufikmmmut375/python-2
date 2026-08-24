# default arguments - is a default value for certain parameters
#                     defaults is used when that arguments is omitted
#                    it makes your functions more flexible , reduces of # of arguments
#                   1. positional , 2. default , 3. keyword , 4.arbitrary

def net_price(list_price , discount , tax ):
    return list_price * (1 - discount) * (1 + tax)

#print(net_price(500)) # all 3 arguments should be present
print(net_price(500 , 0.1 , 5)) 
