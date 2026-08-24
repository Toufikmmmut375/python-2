# also we can extend the functionality of the method by adding methods on the parent class


class Shapes:
    def __init__(self,color,is_filled): 
          self.color = color
          self.is_filled = is_filled

    def describe(self):
        print(f"it is {self.color} and it is {'filled' if self.is_filled else 'not filled'}")      # parents mai jb method use karenge toh self.attributes aaega  

class Circle(Shapes): 
    def __init__(self,color,is_filled,radius):
        super().__init__(color,is_filled) 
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



circle.describe()
square.describe()
triangle.describe()


# what will happen if we creae the same methoad that is in the parent also in the children class?