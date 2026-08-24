def add_sprinkles(func):
    def wrapper(*args,**kwargs):
        print("sprinkels has been added")
        func(*args,**kwargs)
    return wrapper

def add_fudge(func):
    def wrapper(*args,**kwargs):
        print("Adding fudge ")
        func(*args,**kwargs)
    return wrapper    



@add_sprinkles
@add_fudge
def get_ice_creams(flavour):
    print(f"here is your {flavour} ice creme")              


print(get_ice_creams("chocolate"))


# what happens if our base function has arguments ?

# the wrapper functions , is'nt set up to acceps arguments

# ahve to put *args ans **kwargs in the wrapper() and fun()  parameters