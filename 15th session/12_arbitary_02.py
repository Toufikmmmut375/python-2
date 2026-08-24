# (**kwargs)--> arguments , allows you to pass multiple keyword arguments

def display_address(**kwargs):
    print(type(kwargs)) # packed in type of dictionary
    # within this function we can use kwargs as dictionary
    for value in kwargs.values():
        print(value)
    for key in kwargs.keys():
        print(key)   
    for key,value in  kwargs.items():
        print(f"{key} : {value}")     



display_address(street = "ashrafi road ",
                locality = " Farid Nagar",
                district = "Durg",
                city = "Bhilai",
                state = "CHATTISGARH",
                pincode = "40000")


# priority order --> *args , **kwargs
# priority order --> positional arguments -->keyword srguments