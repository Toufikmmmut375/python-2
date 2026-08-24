class Animal:
    def __init__(self,name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating ")    

    def sleep(self):
        print(f"{self.name} is sleeping")    



class Dog(Animal):
    def speak(self):
        print(f"{dog.name} say woof")

class Cat(Animal):
    pass

class Mouse(Animal):
    pass 

# object
dog = Dog("bobby")
cat = Cat("tom")
mouse = Mouse("jerry")

dog.speak()