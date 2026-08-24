def shipping_address(*args , **kwargs):
    for arg in args:
        print(arg , end = " ")
    print()
# if pincode is not given lets suppose
               # print(f"{town}") is wrong since it a dictionary now so to call it we have to call it in dictionary manner
    print(f"{kwargs.get('town')} {kwargs.get('state')}")
    print(f"{kwargs.get('country')} {kwargs.get('pincode')}")
shipping_address("Mr","Chota","Bheem",
                 town = "Dholak pur",
                 state = "U.P",
                 country = "India",
                  )

# output will none 