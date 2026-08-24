# DICTIONARIES IS PAIR OF KEYS AND VALUES

# fruits and their respective calories
fruits = {
          "banana" :     123,
          "apple" :       78,
          "watermelon" : 69 ,
          "coconut" :    250
            }
#print(fruits)

# we will reassign our dictionaries 
"""fruits = sorted(fruits)
print(fruits)  """

# o/p - the keys are in alphabetical order but not only value is not but they are not even get printed
#     - the dictionaries has been converted into a list 


# to convert the dictionaries into a tuple -

"""fruits = sorted(fruits.items())   # the items method will return every {key : value} pair as a tuple
print(fruits)"""



# then will typecast to dictionaries
"""fruits = dict(sorted(fruits.items()))  
print(fruits) # the keys has been sorted"""


# to reverse -

fruits = dict(sorted(fruits.items(), key = lambda item : item[0] ,reverse=True)) # to sort by key
"""def get_key(item):
    return item[0]

fruits = dict(sorted(fruits.items() , key = get_key))"""


fruits = dict(sorted(fruits.items() , key = lambda item : item[1]))  # to sort in values
print(fruits)

