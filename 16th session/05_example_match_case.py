def is_weekend(day):
    match day:
        case "monday":
            return False
        case "tuesday":
            return False 
        case "wednesday":
            return 
        case "thrusday":
            return False
        case "friday":
            return False
        case "saturday":
            return True
        case "sunday":
            return True
        case _ :
            return False
        
user_input = input(" enter a day :")
print(is_weekend(user_input))
        

 # using of 'or' '(|)' --> operator
def working_days(days):
    match days:
        case "Monday" | "Tuesday" | "Wednesday" | "Thrusday" | "Friday":
            return "WORKING DAYS ! "
        case "sunday" | " saturday " :
            return "WEEK END ."
        case _:
            return "invalid" 
print(working_days("Friday"))
        