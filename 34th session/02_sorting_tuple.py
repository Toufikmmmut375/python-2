fruits = ("watermelon" , "pineapple" , "apple" , "banana" , "kiwi")

#fruits.sort()  
#print(fruits)
# output shows 'tuple' object has no attribute 'sort' 





# FOR TUPLE WE HAVE TO USE sorted
fruit = sorted(fruits)
print(fruit) # the output will be give in form of list





# if we want to get the output in the original form that is tuple -
# we can do this
#  fruits = tuple(sorted(fruits))






# TO REVERSE - 
fruit = tuple(sorted(fruits , reverse=True))
print(fruit)