def add_sprinkles(func):
        print("sprinkles has been added")
        func()
    


@add_sprinkles
def get_ice_creame():  # base function (staring)
    print(f"here is your ice creame")

    # see , so to avoid this we need wrapper function


    