# __post_init__(self) method can be used 

from dataclasses import dataclass
@dataclass

class Person:

    name : str 
    age : int 
    is_alive : bool


    def __post_init__(self):
        if self.age < 0 :
            raise ValueError("Age cannot be negative")


person_1 = Person("spongebob" , 30 , False)  
person_2 = Person("bob" , 35 , True)  
person_3 = Person("bob" , -6 , True)  



print(person_2)

print(person_2.name)

# Trick to do with data classes - within a data class after constructing an object,
# the data can automatically call a __post_init__(self) method and we have to define it
# here we can some logic for verification


# now if we want our object to be immutable (can not change the object after constructing  the object)
