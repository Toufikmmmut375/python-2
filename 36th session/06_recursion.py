# FACTORIAL THROUGH ITERATION AND RECURSION
# n! = n * (n-1) * (n-2) * (n-3)......

#i iteration -

def factorial(x):
    result = 1
    if x > 0 :
        for y in range(1,x+1):
            result *= y   # result = 1 * (y=1)=1 --> result = 1 * (y=2)=2 --> result = 2 * (y=3)=6 / so result is 6
        return result    

print(factorial(3))    


# RECURSIVE - 

def factorial(x):
    if x==1:
        return 1
    else :
        return x * factorial(x-1)
print(factorial(4))