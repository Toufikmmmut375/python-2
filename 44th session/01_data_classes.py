# DATA Class -  A special kind of classes that designed mostly for holding data
#            - without writing a lot of the boilerplate code for regular classes.
#            - They automatically generate : __init__ , __repr__ , __eq__


class Person :
    def __init__(self,name,age):
        self.name = name
        self.age=age
        self.is_alive = True

    def __repr__(self):
        return f"name={self.name} , age={self.age} , is_alive={self.is_alive}"


    def __eq__(self,other):
        if not isinstance(other,Person):
            return NotImplemented
        return self.name == other.name and self.age == other.age


person_1 = Person("spongebob" , 30)
person_2 = Person("spongebob" , 30)

print(person_1)


# this class is just holding data   