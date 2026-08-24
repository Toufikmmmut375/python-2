# for object to be mutable

from dataclasses import dataclass
@dataclass (frozen=True ) # this make any object from the data class immutable

class Person:
# making object - 
    name : str 
    age : int 
    is_alive : bool


    def __post_init__(self):
        if self.age < 0 :
            raise ValueError("Age cannot be negative")


person_1 = Person("spongebob" , 30 , False)  
person_2 = Person("bob" , 35 , True)  
person_3 = Person("bob" , 6 , True)  



print(person_2)

print(person_2.name)


# now if we wnat to change person_3's age we wont be able to

person_3.age = 16 # o/p - # for object to be mutable

from dataclasses import dataclass
@dataclass (frozen=True ) # this make any object from the data class immutable

class Person:
# making object - 
    name : str 
    age : int 
    is_alive : bool


    def __post_init__(self):
        if self.age < 0 :
            raise ValueError("Age cannot be negative")


person_1 = Person("spongebob" , 30 , False)  
person_2 = Person("bob" , 35 , True)  
person_3 = Person("bob" , 6 , True)  



print(person_2)

print(person_2.name)


# now if we wnat to change person_3's age we wont be able to

person_3.age = 16 # FrozenInstanceError:


