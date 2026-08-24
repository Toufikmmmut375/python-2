def shipping_address(*args , **kwargs):
    for arg in args:
        print(arg , end = " ")
    print()

    for value in kwargs.values():
        print(value , end =" ")  # 

shipping_address("Mr","Chota","Bheem",
                 town = "Dholak pur",
                 state = "U.P",
                 country = "India",
                 pincode = "04954")