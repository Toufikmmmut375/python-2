# logical operators - allow us to evaluate multiple conditions (or,and,not)
#            or - atleat one conditon must be true
#            and - both conditon must be true
#            not - inverts the condition , if the condition is false then it will make it true and if its false then it will make it true

# or operator 
temp = 25            # here give is the conditons --> temp is 25 and is_temp is false
is_temp = False      # it means its not raining (boolean)
if temp > 35 or temp < 0 or is_temp :         # is_temp is true here , all condition is false here
    print("The event is cancelled")
else :
    print("the event is not cancelled") 



    # and operator 
    temp = 25
    is_temp2 =True
    if temp > 0 and temp < 26 and is_temp2 :
        print("congratulation we are in ")
    elif temp <= 0 :
        print("its cold outside ! ")    
    else :
        print("ooops!")