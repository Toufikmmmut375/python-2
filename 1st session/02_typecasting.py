name = "toufik"
age = 21
gpa = 6.8
is_student = True
# type() is used to know the type of the datatype


# type(name)
# print(type) this is not how its done
print(type(name))
# to change datatype we use str(),int(),float(),bool()
gpa = int(gpa)
print(gpa)

#age = float(age)
#print(age)

age = str(age)
print(age)
# to check 
print(type(age)) # age has been converted to string


#age += 1 # cant be added since age is now a string and 1 is a integer
age += "1"
print(age)

# string to boolean
