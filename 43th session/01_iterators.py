# Iterators - an object that returns elements one at a time
#           - from a sequence (or data stream)
#           - and remembers its position between calls.
#           - A python object is an iterator if it has : (folows the iterator protocol)
#            __iter__() --> Returns the iterator object itself
#            __next__() --> Returns the next item in the sequence
#                          (raises StopIteration when no more items)

# we need to implement these two methods in order for the class to create iterator objects 
import random

class Dice:
    def __init__(self,rolls):
        self.rolls = rolls
        self.count = 0 # internal attribute to keep track of no of rolls


    def __iter__(self):  # it's gonna return itself / when we use this class to create an object and assign it we are simply calling this method 
        return self

    def __next__(self): # this method is inchareg of returning the next item in a sequence
        if self.count < self.rolls:  # roll hote rahe jb tk dono equal na ho jae
            self.count +=1
            return random.randint(1,6)
        else:
            raise StopIteration


dice = Dice(3)

for die in dice :
    print(die)


# also list comprehension can be used

dice = [die for die in Dice(3)]
print(die)