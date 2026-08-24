# aggregation - a relationship where one object contains references to other INDEPENDENT objects
#             - is is a "has-a" relationship  , kind of renting


# composition - the composed object directly owns its components , which cannot exists independently
#             - is a "owns - a" relationship  , kind of owning

class Engine:
    def __init__(self,horse_power):
        self.horse_power = horse_power


class Wheel:
    def __init__(self,size):
        self.size=size

class Car:         #composed , within our car class we will construct some engine and wheel objects
    def __init__(self,make,model,horse_power,wheel_size):  # we can rename parameters
        self.make=make
        self.model=model
        # compositions - 
        self.engine = Engine(horse_power)   # this is where construxtor comes in we will call the constructor of Engine
#       self.wheels = Wheel(wheel_size)  # single wheel object
        self.wheels = [Wheel(wheel_size) for wheel in range(4)] # this list comprehension will create 4 wheel object 

    def display_cars(self):
        return f"{self.make}  {self.model} {self.engine.horse_power} {self.wheels[0].size}"    # why self.make and not car_1.make
# why {self.engine.horse_power} and not self.engine or car_1.horse_power

# the reason the last 3 ones are composition because , we are creating Engine and Wheels object inside class car

# Engine(horse_power) --> engine object
# Wheel(wheel_size)   --> wheel object


# now the class car owns the engine and wheels 


# now creating car object

car_1 = Car(make="Ford" , model="mustang" , horse_power="550 Hp" , wheel_size=18)


# print(car_1.make)

# to avoid ek ek kr ke print krna , what we can do is make a method to display car
print(car_1.display_cars())