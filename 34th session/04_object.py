class Fruits:
    def __init__(self,name,calories):
        self.name=name
        self.calories = calories

    def __repr__(self):  #********MAGIC METHOD*************  
        return f"{self.name} : {self.calories}"

#object :- list of object
fruits = [Fruits("apple" , 240) ,
          Fruits("guava" , 99) ,
          Fruits("peach" , 85 ),
          Fruits("coconut" , 300)]      

#print(fruits)

# to sort this list :-

fruits = sorted(fruits , key= lambda fruit : fruit.name)  # "For every Fruit object, look at its name, and use that name for sorting."
print(fruits)

"""Fruits("apple" , 240) --> temperoroy becomes fruit
   Fruits("guava" , 99)  --> temperoroy becomes fruit """ #and so on


# agr __repr__ use na kare toh o/p jasa mil raha vaise nahin milta , vo memory address ke form mai aata , 
# jab hum print kr rahe hai to __repr__  ko call kiya jaa raha hai.

# TO reverse :-
fruits = sorted(fruits , key= lambda fruit : fruit.name , reverse=True)
print(fruits)

# TO SORT IN TERMS OF CALORIES :-

fruits = sorted(fruits , key= lambda fruit : fruit.calories)
print(fruits)


# TO REVERSE IN TERMS OF CALORIES
fruits = sorted(fruits , key=lambda fruit : fruit.calories , reverse=True)
print(fruits)