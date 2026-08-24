# list[]--> changable,ordered,dublicated are allowed
fruits = ["apple","banana","orange","cocunut"]

# to determine the lenght of the list
print(len(fruits))

# "in" operator is used to know if that element is in the list or not
# gives boolean result.

print("apple" in fruits)
print("pineapple" in fruits)

# CHANGING VALUES
fruits[1]= "popcorn"
for fruit in fruits:
    print(fruit)

# TO ADD AN ELEMENT IN A LIST IN LAST
fruits.append("Toufik")
print(fruits)   
# TO REMOVE AN ELEMENT IN A LIST 

fruits.remove("Toufik")
print(fruits)

# TO ADD AN ELEMENT IN A LIST ANYWHERE
fruits.insert(2,"apriocot")
print(fruits)

# SORT IN ALPHABETICAL ORDER
fruits.sort()
print(fruits) 

# REVERSING THE LIST (NOT ALPHABATICALLY)
fruits.reverse()
print(fruits)

# NOTE - to reverse in alphabatical order , first sort that make it in
#        alaphabatical order then reverse it that make it reversed in
#        alphabatical order.


# RETURNING INDEX VALUE
fruits.index("orange")
print(fruits)   


# TO COUNT NUMBER OF ELEMENTS
fruits.count("banana")
print(fruits) # dublicates are allowed in list


# TO CLEAR A LIST
fruits.clear()
print(fruits)
