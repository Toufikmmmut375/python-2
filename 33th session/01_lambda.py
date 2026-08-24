#   lmbda x: x*2
# Lambda function - A small anonymous function for a one time use (throw away function)
#                 - They take any number of arguments , but have only one 'expression'
#                 - helps keeps the namespace clean and is useful with higher order functions
#                 - higher order function - 'sort()' ; 'map()' ; 'filter()' ; 'reduce( )'

# generally lambda function is use inside the higher order function



double = lambda x: x*2
print(double(3))

add = lambda x ,y : x+y
print(add(4,6))

max_value = lambda x , y : x>y
print(max_value(3,5))


gr8er_value = lambda x , y : x if x > y else y 
print(gr8er_value(3,5))

greater_value = lambda x ,y :f" the greater number is : {x if x > y else y}" 
print(greater_value(3,5))


min_value = lambda x , z : x if x < z else z
print(min_value(66,9))

# x and y above are parameter (before :) and that is expression

# also can be used concatenate a 'string'

full_name = lambda first , last : first + " " + last 
print(full_name("spongebob" , "squarepants"))


# to check is the number is even

even_num = lambda x : "even" if x % 2 == 0 else "odd"
print(even_num(55))
print(even_num(55+1))


# age checking 
age_verification = lambda x : "you are an adult" if x > 18 else " you are not an adult"
print(age_verification(64))
print(age_verification(14))
