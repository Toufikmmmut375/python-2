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

    def describe(self):
            print(f"it is a circle and has an area of {3.14 * self.radius * self.radius}")
            super().describe()        #****************************************8************************************ last  we can change the output if we want this first and the above one simply just by rearranging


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



circle.describe() # output is of the children class instead of the parent class
#square.describe()
#triangle.describe()

# if we want to use the children class as well as parent class so we can use super() class to extend functionality 


# same can be done for triangle and square