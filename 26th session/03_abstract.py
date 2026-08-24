from abc import ABC , abstractmethod

class Vehicel(ABC):

    @abstractmethod
    def go(self):
        pass


    @abstractmethod
    def stop(self):
        pass


class Car(Vehicel):
    def go(self):
        print("you should go ....")

    def stop(self):
        print("stop!!!!!")    


class Motorcycle(Vehicel):
    def go(self):
        print("ride the motorcycle")

    def stop(self):
        print("stop riding the motor cycle")


class Boat(Vehicel):
    def go(self):
        print("float the boat")

    def stop(self):
        print("dont float the boat") 

boat = Boat()
motorcycle = Motorcycle()
boat.go()  
boat.stop()     
motorcycle.go()
motorcycle.stop()
car = Car()
car.go()
car.stop()
