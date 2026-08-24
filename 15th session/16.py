def shipping_address(*args , **kwargs):
    for arg in args:
        print(arg , end = " ")
    print()

     
               # print(f"{town}") is wrong since it a dictionary now so to call it we have to call it in dictionary manner
    if "pincode" in kwargs:
        print(f"{kwargs.get('town')} {kwargs.get('state')}")
    
    
    print(f"{'country'}")



shipping_address("Mr","Chota","Bheem",
                 town = "Dholak pur",
                 state = "U.P",
                 country = "India",
                 )

# rewatch L - 35