def add_sprinkles(func):
    def wrapper():
        print("sprinkles has been added")
        func()
    return wrapper


@add_sprinkles
def get_ice_creame():  # base function (staring)
    print(f"here is your ice creame")

get_ice_creame()  


# why the wrapper function is necessary ? 
# if we remove the calling to function (get_ice_creame) , it will still print the two statements without calling it

