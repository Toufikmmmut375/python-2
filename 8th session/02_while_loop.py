age = int(input("Enter Your Age : "))

while age < 0:
    print("Age shoud not be negative :")
    age = int(input("Enter Your Age : "))
    
if age == 0 :
    print("You have not born yet :")    

if  19 >= age >= 13 :
    print("Your are a teenager :")

elif 29 > age > 20 :
    print("Your are in your 20s")

print(f"you are {age} years old")
