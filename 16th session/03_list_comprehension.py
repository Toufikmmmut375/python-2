# list comprehension - a concise way to create "lists" in python
#                    - compact and easier to read than traditional loops
#       format       -[expression , for value in iterable , if condition]
                    
doubles = []
for x in range(1,11):
    doubles.append(x * 2)
print(doubles)

for double in doubles:
    print(double , end = " ")
print()
#INSTEAD WE CAN DO THIS :->
#doublez = [expression , for value in iterable]
doublez = [x * 2 for x in range(1,11)]
triples = [y*3 for y in range(1,11)]
squared = [z**2 for z in range(1,11)]

print(doublez)
print(triples)
print(squared)

# STRINGS :->
fruits = ["apple","orange","banana","grapes"]
# make every elemnt uppercase
upper_case_fruits = [fruit.upper() for fruit in fruits ] 
# also we can do this same thing
#upper_case_fruits = [fruit.upper() for fruit in ["apple","orange","banana","grapes"] ] 

print(upper_case_fruits)

# to print only first letter of every element in the list
cars = ["bmw","honda","tata","jaguar","maruti"]
letter = [car[0] for car in cars]
print(letter)

# CONDITONAL 
numbers = [1,-3,5,-2,9,-7,4]
positive_number = [number for number in numbers if number >= 0] # if we dont want expression we can return the same value
negative_number = [number for number in numbers if number < 0]
print(negative_number)
print(positive_number)

# modulus (%) operator --> give the reminder
even_number = [num for num in numbers if num % 2 == 0]
print(even_number)
# even and whole number
positive_even_number = [num for num in numbers if num % 2 == 0 and num > 0]
print(positive_even_number)


# odd numbers -->
odd_numbers = [num for num in numbers if num % 2 !=0]
print(odd_numbers)

grades = ["88","99","30","69","50","49"]
passing_grades = [grade for grade in grades if grade > "55"]
print(passing_grades)