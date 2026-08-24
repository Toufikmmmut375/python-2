def add(a,b):
    return a + b

def sub(a,b):
    return a - b
print(__name__)
if __name__ == "__main__" :  # continiuty of 23rd line of program module
    print("this is a simple calculator program ! ")
    a = int(input("enter the value of a :"))
    b = int(input("enter the value of b :"))

    print(f"the addition of a and b is : {add(a,b)}")
    print(f"the subtraction of a and b is : {sub(a,b)}")

# these function add() and sub () are reusable and can be used to code other python programs 

#by using ,  if __name__ == "__main__" :  , what happenes is the code beneath the dunder line will 
# execute only if the module is run directly and if we import this module so the code will on executed

# explain -

# if __name__ = "__main__"

# the name is variable 
# the name is going to be equal to dunder main if we execute this module directly

# execute the program here and there 
# when execute here - print(__name__)- gives - __main__and 
# when execute there - print(__name__)- gives - calculator