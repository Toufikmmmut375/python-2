# WE CAN HIDE ATTRIBUTES TO-
from dataclasses import dataclass , field
@dataclass (frozen=True ) # this make any object from the data class immutable

class Person:
# making object/ATTRIBUTES
    name : str 
    age : int 
    is_alive : bool
    passward : str = field(repr=False)  # field is a special helper function used inside dataclasses , used to coustomise how individual attributes behave
# by settig repr = False  --> we are saying that when we display our object , this attribute is going tobe hidden

    def __post_init__(self):
        if self.age < 0 :
            raise ValueError("Age cannot be negative")

# now we have to pass in person object when we construct a person object
person_1 = Person("spongebob" , 30 , False, "pineapple123")  
person_2 = Person("bob" , 35 , True , "123")  
person_3 = Person("bob" , 6 , True , "oops")  



print(person_2) # IN O/P - passward is hidden
print(person_3.passward) # we can call it when we need it directly



# NEW CONCEPT ---> __post_init__(self): for methods 
#                               if......:
#                                 raise xyzerror print("xyzzz...") 

# TO HIDE ATTRIBUTES --> field(repr = False) in object



# IMMUTABLILITY ---> 
# @dataclass(froze = True)