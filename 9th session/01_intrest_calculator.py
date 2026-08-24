principle = 0 # defining the variable
rate = 0
time = 0
while principle <= 0 : # agr (-ve)or 0 input dalenge toh hamesha   | yeh wala line aaega
    principle = float(input("Enter the principle value : "))#   <--|
    if principle <=0 :
      print("principle can be less than or equal to zero")
    

while rate <= 0 :
     rate = float(input("Enter the Rate of intrest : "))
     if rate<=0:
      print("Rate of intrest can't be less than or equal to zero ")

while time <= 0 :
   time = float(input("Enter the amount of time : "))
   if time<=0:
      print("time cant be 0 nor negative")
     
final_amount = principle * pow((1+rate/100),time)
print(final_amount)
   




print(principle) 
print(rate)    
print(time)
