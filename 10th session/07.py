import time
my_time = int(input("Enter time in seconds : "))
for x in range (my_time,0,-1) :  # == same as for x in range reversed((0,my_time)):
 time.sleep(1)
 second = int(x % 60) # % 60 is used to aviod going above 60.
 minutes = int(x / 60) % 60 # instead we can use-> minutes = (x//60)%60| //--> means integer division (no decimal).
 hours = int(x/3600)
 print(f"{hours:02}:{minutes:02}:{second:02}") # :02-> 2 digit tk show krna hai and 0 --> shows zero padding 


print("TIME'S UP !")