# match - case statements (switch) --> an alternative to using 'elif' statements
#                                   execute some code if a value matches a 'case'
#                                benefits: cleaner and syntax is more readable


def day_of_week(day):
    if day == 1:
        return " it's sunday"
    elif day == 2:
        return " it's monday"
    elif day == 3:
        return " it's tuesday"
    elif day == 4:
        return " it's wednesday"
    elif day == 5:
        return " it's thrusday"
    elif day == 6:
        return " it's friday"
    elif day == 7:
        return " it's saturday"
    else:
        return "invalid day"
    
print(day_of_week(1))
day = int(input("enter the day "))
print(input(day_of_week(day)))


# instead we can use 'match' case



def day_of_week(day): # day is parameter
    match day:
     case 1:
        return " it's sunday"
     case 2:
        return " it's monday"
     case 3:
        return " it's tuesday"
     case 4:
        return " it's wednesday"
     case 5:
        return " it's thrusday"
     case 6:
        return " it's friday"
     case 7:
        return " it's saturday"
     case _:      # it is kind of else
        return "invalid day"
       
print(day_of_week(4)) # 4 is argument