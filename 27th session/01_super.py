# super() --> function used in a child class (subclass) , to call 'methods' from a parent class (superclass)
#allows us to extend the functionality of the inherited methods                         
# methods ko call krne wali ninja technique from parents class in children class.

class Circle:
    def __init__(self,color,is_filled,radius):
        self.color = color
        self.is_filled = is_filled
        self.radius = radius


class Square:
    def __init__(self,color,is_filled,width):
            self.color = color
            self.is_filled = is_filled
            self.width = width

class Triangle:
    def __init__(self,color,is_filled,width,height):
                self.color = color
                self.is_filled = is_filled
                self.width = width
                self.height = height



# what they have in common ? -->
# color , is_filled  --> can be done through super() parents class

# different is width , height , radius --> if want to change it , have to do it manually

# we can put all common in parent class