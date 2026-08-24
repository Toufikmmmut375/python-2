import random
low = 1
high = 100
guesses = 0 # to keep track of number of gusses
number = random.randint(low,high)

while True:
    guess = int(input(f"Enter a number between {low} : {high} "))
    guesses+=1

    if guess<number:
        print("you number is low ")
    elif guess>number :
        print("your number is high")
    else:
        print("you have gussed right")
        
        break
    
print(f"it takes you{guesses} gusses")    
    