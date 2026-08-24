# Decorator - A function that extends the behaviour of another function
#           - with out modifying the base function
#           - pass the base function as an argument to the decorator

#           @add_sprinkels             # decorator
#           get_ice_cream("vanilla")  # base function


# here decoator (add_sprinkels) is extending the behaviour of the base function (get_ice_creame)

# its like adding something to the base function without changing the base function

# a decorator fun ction is going to have one parameter , (function)  
# we are going to pass a function to our decorator's function


def add_sprinkles(func):
    def wrapper():
        print("sprinkles has been added")
        func()
    return wrapper


@add_sprinkles
def get_ice_creame(flavour):  # base function (staring)
    print(f"here is your {flavour} ice creame")

get_ice_creame("chocolate")   