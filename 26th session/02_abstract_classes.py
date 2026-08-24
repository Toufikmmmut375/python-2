# abc - abstract base classes
from abc import ABC , abstractmethod
# dont want to create a vehical object so make it a abstract class
class Vehical(ABC): # Vehical class is now an abstract class , (ABC)-inherit from abc
    # also we can add abstract methods which is inherited by its children
    # to declare an abstract method we need to use (@) 

    @abstractmethod # what that should all vehicals can do
    def go(self): # we declare methods but dont define them , do that in children class
        pass


    @abstractmethod
    def stop(self):
        pass

# prove that we cant instantiate object from abstract class :-

# vehical = Vehical() # calling object cant do it , for that we need to inherit-


class Car(Vehical): # children class
    # if we inherit from  the vehical class in car class then we need to include the abstract methods from the 
    # vehical class into the car class
    # we have to finish defining these abstract methods
    def go(self):
        print("you go ")


    def stop(self):
        print("you stop")    

car = Car() # object can't

car.go()
car.stop()