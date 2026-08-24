
class Rectangle:
    def __init__(self,lenght,breadth):
        self._lenght = lenght
        self._breadth=breadth

    @property  # (decorator)
    def lenght(self):
        return f"{self._lenght:.2f} cm"
    @property
    def breadth(self):
        return f"{self._breadth:.2f} cm"
        

        
rectangle = Rectangle(4 , 5)


#these are meant to be to be used internally
print(rectangle._lenght)
print(rectangle._breadth)  

# 4 , 5 toh print hoga but...

print(rectangle.lenght)
print(rectangle.breadth) 