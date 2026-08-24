# polymorphism - greek word means to have many forms or faces
#                poly - many
#                morphe - form


# two ways to achive polymorphism - 
#                                  1. inheritance - an object could be treated of the same type as a parent class
#                                  2. "Duck typing" = object must have necessary attributes/methods



class Shape:
    pass

class Circle(Shape):
    pass

class Square(Shape):
    pass

class Triangle(Shape):
    pass

# objects - 
circle = Circle() 
square = Square()
triangle = Triangle()


# circle is circle and it is also shape , same goes for squre and triangle , but 
# circle is not triangle nor square and vice versa
# what they all have in common - shapes 
# making a list of shapes

shapes = [Circle() , Square() , Triangle()] # onjects of circle , square and triangle 
# circle is circle and it is also shape , same goes for squre and triangle 
# each of these object have 2 forms , they are themselves and they are shapes