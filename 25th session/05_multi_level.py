class Animal():
    def eat(self):
        print("this animal is eating")

    def sleep(self):
        print("this animal is sleeping")

class Prey(Animal):
    def killed(self):
        print("this animal get eaten")
class Predator(Animal):
    def kill(self):
        print("this animal eats")
class Rabbit(Prey):  # multiple inheritance
    pass
class Hawk(Predator):
    pass
class Fish(Prey , Predator):
    pass

rabbit = Rabbit()
hawk = Hawk()
fish = Fish()

 
rabbit.killed()
rabbit.eat()

# Rabbit --> Prey --> Animal

# see next file