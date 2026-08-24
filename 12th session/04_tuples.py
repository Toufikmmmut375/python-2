# tupels()--> ordered,unchangable,dublicates ok , faster than list

fruits = ("apple","banana","orange","kiwi","apple")
"""
# TO DISPLAY DIFFERENTS ATTRIBUTES/METHODS TO A SET -
print(dir(fruits))

# FOR INDEPTH DESCRIPTION OF THESE METHODS - 
print(help(fruits))

# TO DETERMINE THE LENGHT OF THE SET
len(fruits)

# "in" operator --> give boolean value

print("apple" in fruits)
"""

# INDEXING
print(fruits.index("kiwi"))

# COUNTING 
print(fruits.count("apple"))

# TUPLES ARE IERATABLE
for fruit in fruits :
    print(fruit)