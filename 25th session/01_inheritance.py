# inheritance - allows a class to inherit attributes and methods from another class
#               help with code reusability and extensibility
#               class Child(Parent)
#                       sub(super) classes

class Animal:
    def __init__(self,name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating ")    

    def sleep(self):
        print(f"{self.name} is sleeping")    



class Dog(Animal):
    pass

class Cat(Animal):
    pass

class Mouse(Animal):
    pass 

# object
dog = Dog("bobby")
cat = Cat("tom")
mouse = Mouse("jerry")

print(dog.name)
print(dog.is_alive)
dog.eat()
dog.sleep()