# variable scope - where a variable is visible and accessible
# scope resolution - (LEGB) Rule --> LOCAL->ENCLOSED->GLOBAL->BUILT IN

def fun1():
    a = 1
    print(a)

def fun2():
    b = 2
    print(b)

fun1() # invoking the functions
fun2()

# Variable declared within a function have a local scope
# variable a is local to fun1(), and is variable b is to fun2()
# functions can't see inside other functions
"""
def fun1():
    a = 1
    print(b)

def fun2():
    b = 2
    print(a)
    """

# this is not possible , fun1() can't see inside fun2() variable and vice versa
# this is why variable scope comes so that function can see on each other
def happy_birthday(name , age):
    print(f"haapy birthday {name}")
    print(f"you are {age} years old")

def main():
    name = "bro"
    age = 21
    happy_birthday(name,age)

main()        

# we can create different versions of the same variable
def fun3(x):
    x = 3
    print(x)

def fun4(x):
    x = 4
    print(x)    

fun3(4)
fun4(4)

# we have two different version of x , a local version of 
# found in fun3() and local version of x found in fun4()
# if there is no local version of variable then the function moves
# to the enclosed version of the variable (inside loop):->(function inside a function)


def fun5():
    x = 5
    def fun6():
        x = 6
        print(x)

    fun6()

fun5()    


# if this is like this o/p will be 6
# if x = 5 hat gaya then o/p will be 5

def fun5():
    x = 5
    def fun6():
       # x = 6
        print(x)

    fun6()

fun5()

# if local variable is not present then enclosed variable dekha jata hai

# GLOBAL -->


def fun9():
    print(x)

def fun8():
    print(x)

x = 3 

fun9()
fun8()

# o.p will be 3 , 3

# if local variable and global both are present then it will print the local one

def fun09():
    x = 5
    print(x)

def fun08():
    x = 7
    print(x)

x = 3 

fun09()
fun08()

# if built in and global version is present then it will print the global version

from math import e

def fun01():

   print(e)

e = 3
fun01()

# priority order is present  LEGB