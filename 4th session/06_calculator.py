operator = input("Enter the operation to perform (+,-,*,/)")
num_1 = float(input("Enter the first number"))
num_2 = float(input("Enter the second number"))

if operator == "+":
   result = num_1 + num_2
   print(round(result))

elif operator == "-" :
    result = num_1 - num_2
    print(round(result))
elif operator == "*" : 
       result = num_1 * num_2
       print(round(result))       
elif operator == "/" :
   result = (num_1/num_2)
   print(round(result))

else : 
    print(f"this {operator} is not a correct operator")

