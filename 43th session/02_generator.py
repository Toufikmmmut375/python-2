# GENERATOR - function that behaves like an iterator(it can be used in a for loop)
#           - Pause a function, returns a value, then resumes
#           - Uses 'yield' instead or 'return'
#           - Iterate without loading everything into memory (ex . reading large files ) 
#           - return = pouring bucket 
#           - yeild = drip faucet



def count_to(n): #-------------------------------------------------------------------------------------------------
    numbers = []
    count = 1
    while count <=n:
        numbers.append(count)
        count+=1                                                                                                        #|
    return numbers    # return a list of numbers                                                                         |
#                                                                                                                        |
#                                                                                                                        |
# since we are returning a list , this function (count_to(n)) will behave as an iterator , so can use it in a loop       |
                                                                                                                        #|
                                                                                                                       # |
number = int(input("Enter a number  to count upto : "))  # 5                                                             |
                       #                                                                                                 |
for n in count_to(number): # 5                                                                                         # |      
    print(n)


# if we return a lot of data like input - 10000000000000000000000000000  - memory error


# problem we are returning to much data / return numbers

# rather than just be a regular function we can convert the function to be a generaor , so we receive the number just one at a time 