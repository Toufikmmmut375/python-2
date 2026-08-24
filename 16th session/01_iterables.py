# iterables - is a category , an object/collection that can return its elements one at a time , using loop
#           - allowing it to be  iterate over in a loop

# lists are considered iterables:->
numbers = [1,2,3,4,5]
for number in numbers:
    print(number)

# to reverse
nums = [1,2,3,4,5,6]
for num in reversed(nums):
    print(num , end = " ")

# Tuples is also iterables
number = (0,1,2,3,4,5)
for num in numbers:
    print(num)    

# Sets are also iterables

fruits = {"apple","banana","orange","kiwi"}
for fruit in fruits: # sets are not revrsible
    print(fruit)     


# Strings are also iterables1
strings = "toufik khan"
for string in strings:
    #print(string)
    print(string , end = " ") 

# Dictionary - every element is a key:value pair
print()
my_dictionary = {"A" : 4, "B" : 2, "C": 5}
for key in my_dictionary.keys():
    print(key)

for value in my_dictionary.values():
    print(value)

for key,value in my_dictionary.items():
    print(f"{key} = {value}")    