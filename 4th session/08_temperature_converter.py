temperature = float(input("Enter the temperature here : ")) # 
unit = input("Enter the the unit of temperature (F) or (C) ")
if unit == "C" :
    temperature = ((temperature) * 9/5 ) + 32 # if temperature is not on float then string ko int se * nahi lr sakte
    unit = "Fahreniet"
    print(f"{temperature} is the value in {unit}")

elif unit == "F" :
    temperature = (temperature - 32) * 5/9
    unit = "Celcius"
    print(f"{temperature} is the value in {unit}")

else :
    print(f"{unit} is invalid unit")        