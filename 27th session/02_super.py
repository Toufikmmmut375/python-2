class Shapes:
    def __init__(self,color,is_filled): # constructor
          self.color = color
          self.is_filled = is_filled
# we have to pus super class inside every constructors , we have to call the constructor from the parent known as super class
class Circle(Shapes): # inherit from parent
    def __init__(self,color,is_filled,radius):
        super().__init__(color,is_filled) # super().call the constructor of the parent class
        self.radius = radius


class Square(Shapes):
    def __init__(self,color,is_filled,width):
            super().__init__(color,is_filled)
            self.width = width

class Triangle(Shapes):
    def __init__(self,color,is_filled,width,height):
            super().__init__(color,is_filled)
                
            self.width = width
            self.height = height


# creating onjects
circle = Circle(color= "red",is_filled=True,radius=5)
print(circle.color) 
print(circle.is_filled)
print(circle.radius)           

print()

square = Square(color= "blue",is_filled=True,width=5)
print(square.color) 
print(square.is_filled)
print(square.width)    

print()

triangle = Triangle(color= "white",is_filled=False,width=5,height=7)
print(triangle.color) 
print(triangle.is_filled)
print(triangle.width)
print(triangle.height)


# use of super() class to reuse constructor of the parent class