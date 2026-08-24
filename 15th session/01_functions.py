# functions - a block of reusable code,
#            place () after| the function name |to invoke it.


def happy_birthday():
    print("happy birth day")
    print("to you")
    print("may god have mercy on you")

# to print 3 times
happy_birthday()  # invoke the function / calling the function+
happy_birthday()
happy_birthday()    

# TO SEND DATA DIRECTLY TO THE FUNCTION

def goat(name): # name here is parameter --> kind of data that has been send to function or temperory variable
    print(f"the 1st goat is {name}")
    print(f"the 2nd goat is {name}")
    print(f"the 3rd goat is {name}")

goat("an animal") # data send to functions should be in("") and are called arguments 
goat("goat")    
goat("2 leged")  


# to print data after every sentence
def goat(name): # name here is parameter --> kind of data that has been send to function or temperory variable
    print(f"the 1st goat is {name}")
    print(f"the 2nd goat is ")
    print(f"the 3rd goat is ")

goat("an animal") # data send to functions should be in("") and are called arguments 
goat("goat")    
goat("2 leged")

