from abc import ABC , abstractmethod

class Shape:
    @abstractmethod
    def area():
        pass

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius


    def area(self):
        return 3.14 * self.radius ** 2


class Square(Shape):
    def __init__(self,width):
        self.width=width

    def area(self):
        return self.width **2   

class Triangle(Shape):
    def __init__(self,width,height):
        self.width = width
        self.height = height

    def area(self):
        return 0.5 * self.width * self.height    


class Pizza(Circle):#**************************************************************
    def __init__(self,topping,radius):
        self.topping = topping
        super().__init__(radius) #**************************************************

 

# now passing arguments to the object

shapes = [Circle(4) , Square(3) , Triangle(3,5) , Pizza("margareta" , 15)] # due to the inclusion of pizza o/p is pizza obj has no attribute 'area'

# adding abstract class

# now iterate over the list

for shape in shapes :
    print(shape.area()) # since pizza is inside shapes list