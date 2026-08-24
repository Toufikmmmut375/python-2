principle = 0 # defining the variable
rate = 0
time = 0
# while True -> true will always be true 

while True : # under will continously run until we put break
    principle = float(input("Enter the principle value : "))
    if principle <0 :
      print("principle can be less than or equal to zero")
    else :
       break # break nahi lagaenge toh bar bar yehi print hoga

while True :
     rate = float(input("Enter the Rate of intrest : "))
     if rate<0:
      print("Rate of intrest can't be less than or equal to zero ")
     else :
        break 
     
while True :
   time = float(input("Enter the amount of time : "))
   if time<0:
      print("time cant be 0 nor negative")
   else :
      break
     
final_amount = principle * pow((1+rate/100),time)
print(f"your final amount after {time} is {final_amount:.2f}")
   




print(principle) 
print(rate)    
print(time)
