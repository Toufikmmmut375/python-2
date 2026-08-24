# all we can from the previous code that a class that contains data , so we can use 
# dataclass instead

from dataclasses import dataclass

@dataclass # to make this class a data class we have to add decorator
class Person:
    # instead of defining __init__(self,age,name).....we dont need it , it is provided to us
    # just list the attribute and data type - 
    name: str
    age: int
    is_alive: bool = True     # this is how we can store a defaut value


person_1 = Person("spongebob" , 30)  
person_2 = Person("bob" , 35)  

print(person_1)
print(person_2)


# here we dont want write __repr__ , whern we print an object we automatically call the __repr__ method , we dont have to writew it 
# data class will provides us 


# same goes with__eq__  :- when we call the object below it will call it internally
print( person_1 == person_2)  # output will be false 
# if the object has the same age and name then it will return true