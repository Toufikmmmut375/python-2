# now if want to add name to fish , rabbit , hawk etc we dont have to had speerately (self,name) etc we can just put it in  
# parent class and it will work for everyone

class Animal():
    def __init__(self,name): # new addition from previous
        self.name = name 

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


#object-
rabbit = Rabbit("bobby") # new 
hawk = Hawk("pob")
fish = Fish("lop")

 
rabbit.killed()
rabbit.eat()

print(rabbit.name)

# def mai hamesh (self) lagega 
# methods mai call krne ke liye () lgta hai bs (functions)
# 

