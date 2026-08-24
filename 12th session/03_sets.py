# sets{}-->unordered,immutable(can not alter the values),can add/remove the
#          elements, no dublicates , no indexing(due to unordered)

# UNORDERED (every time we print it gives new value)

fruits = {"apple","pineapple","banana","coconut"}
print(fruits)

# TO DISPLAY DIFFERENTS ATTRIBUTES/METHODS TO A SET -
print(dir(fruits))

# FOR INDEPTH DESCRIPTION OF THESE METHODS - 
print(help(fruits))

# TO DETERMINE THE LENGHT OF THE SET
len(fruits)

# "in" operator --> give boolean value

print("apple" in fruits)


# TO ADD 
fruits.add("pizza")
print(fruits)
# TO REMOVE
fruits.remove("pizza")
print(fruits)


# TO REMOVE FIRST ELEMENT (random in sets case(due to unordered))

fruits.pop()
print(fruits)


# TO CLEAR A SET

fruits.clear()
print(fruits)