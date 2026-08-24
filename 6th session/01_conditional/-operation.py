# conditional expression - one line shortcut for if else statements 
# formula will be - ("x" if condition else "y")
num = -19
print("positive" if num > 0 else "negative")

num_2 = 5
result = "EVEN" if num_2 % 2 == 0 else "ODD"
print(result)

a = 9 
b = 8

min_num = b if b < a else a
print(min_num)
max_num = a if a > b else b
print(max_num)
#----------------------------------------------
age = int(input("Enter your age"))
age = "ADULT" if age >=18 else "CHILD"
print(age)
#----------------------------------------

age_2 = int(input("Enter your age"))
print("adult" if age_2 >= 18 else "child")

#----------------------------------------------

print("adult" if int(input("enter your age")) >=18 else "child")