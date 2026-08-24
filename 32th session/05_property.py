# @property - decorators used to define a method as a property (it can be accessed like an attribute)

# benefits :  add additional logic when read , write or delete attributes
#      gives us --> getter method for - read ; --> setter method for write ; --> deleter method for delete 

class Rectangle:
    def __init__(self,lenght,breadth):
        self.lenght = lenght
        self.breadth=breadth

    @property  # (decorator)
    def lenght(self):
        pass
    @property
    def breadth(self):
        pass 

        
rectangle = Rectangle(4 , 5)

print(rectangle.lenght)
print(rectangle.breadth)


# now if want to print after 4 and 5 one decimal point and a cm we can do it by property



# after using property decorator we access the lenght and breadth of the rectangle , |
#print(rectangle.lenght)                                                               <--|
#print(rectangle.breadth)


# will be returned with with whatever is within the methods of property decorator.
#  |-->

"""  @property  # (decorator)
    def lenght(self):
        pass
    @property
    def breadth(self):
        pass """

# also we have to make changes to the attribute as well  , make the attribute private :->
# tell that we can't access the attribute directly , (technically we can)
# self._lenght , self._breadth
