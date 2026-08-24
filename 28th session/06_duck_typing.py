class Animal:
    alive = True

class Dog(Animal):
    def speak(self):
        print("WHOOF!")

class Cat(Animal):
    def speak(self):
        print("MEWO")

class Car:       #************************************
    def sound(self):
        print("HAWNK!")       

animals = [Dog() , Cat() , Car()] #*********************************
for animal in animals:
    animal.speak() 

# the car aobj has no attribue 'speak'    