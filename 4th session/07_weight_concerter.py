# weight convert
weight = float(input("Enter your weight either in (Kg) or (Lbs)"))
unit = input("Enter the unit of your weight (K) or (L)")
if unit == "K" :
    weight = weight * 2.2046226218
  #  print(weight)
    unit = "Lbs"
    print(f"your weight is {weight} {unit}")

elif unit == "L" :
    weight = round(weight / 2.2046226218,1) # round off jisko krna hai uspe lagega round() function
    #print(weight)
    unit = "Kg" 
    print(f"your weight is {weight} {unit}")
    
else :
    print(f"{unit} is not a valid unit")

