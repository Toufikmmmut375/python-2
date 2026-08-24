# Generator expression - Similar to list comprehension but uses () instead of []
#                      - creates a generator (that's iterable) that yields values one at a time
#                      - no need to define a function or use yield
#                      - less flexibility than a generative function and not usable
#                      - FORMAT - object = (expression for values in iterable if condition)

def count_upto(n):
    count = 1
    while count <= n:
        yield count
        count += 1
# this yield value one at a time , we are going to use similar code but with the help of generator expression
# Generative expession return an object and the object is iterable  (can use in a for loop)

number = int(input("Enter a number to count upto : ")) #/ int-because generally user input is an string 
# object name - counter
counter = (count for count in range(1,number+1))



count_upto(5)        
for number in count_upto(5):
    print(number)