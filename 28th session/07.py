class Animal:
    alive = True

class Dog(Animal):
    def speak(self):
        print("WHOOF!")

class Cat(Animal):
    def speak(self):
        print("MEWO")

class Car:       #************************************
    def speak(self):
        print("HAWNK!")       

animals = [Dog() , Cat() , Car()] #*********************************
for animal in animals:
    animal.speak() 

# now it will print    

    print(animal.alive) # baki dono ka toh print kiya but car has no attribute 'alive' 