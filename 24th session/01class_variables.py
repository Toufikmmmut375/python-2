# class variables - shared among all instance (objects) (creating from a class) of a class 
# instance variable is defined inside the constructor .
# instance variable -->self.model = model , self.year = year
# class variable is defined outside the constructor
# class variable allows us to share data among all objects created from that class
# with instance variable each object has their own version


class Car:
    wheels = 4 #---------------------------------> this is called class variable 


    def __init__(self,model,year):
        self.model = model #---------------------> this is instance variable
        self.year = year


# with instance variable every object has there unique varibale
# whereas in class varible every object has only one object       