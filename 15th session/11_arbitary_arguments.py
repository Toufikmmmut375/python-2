#  (*)--> unpacking operator
#     *args - allows us to pass multiple non-key arguments


def add(x,y):
    return x + y
 

print(add(1,2))# ok
# but
#print(add(1,2,3)) # invalid


# here we can use unpacking operators
def addition(*args): # the args afetr the * can be anything it is kind of a name only
    #print(type(args)) # tuples
    total = 0
    for arg in args:
        total+=arg
    return total

 
addition(1,2,3) # these arguments that is passed into the function will be packed in form of tuple
print(addition(1,2,3))


# example - 2
def name_display(*names):
    for name in names:
        print(name , end = " ")

name_display("mr","spongebob","joseph","squarepants")       