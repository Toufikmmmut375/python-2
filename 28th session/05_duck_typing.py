# duck typing - another way to achive polymorphism besides inheritance  
#             - object must have the minimum necessaryattributes/methods
#             - "if" it looks like a duck and quacks like a duck , it must be a duck
# obj can be treated as if they are different (polymorphism)
# if an object resembels another , it could also be treated of that type


class Animal:
    alive = True

class Dog(Animal):
    def speak(self):
        print("WHOOF!")

class Cat(Animal):
    def speak(self):
        print("MEWO")
       

animals = [Dog() , Cat()]
for animal in animals:
    animal.speak()        # --> 1st dog.speak() hoga then cat.speak() hoga


# add a class that has nothing to do with animal class