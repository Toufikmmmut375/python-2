import random
lowest_number = 1
highest_number = 100
guesses = 0
is_running = True
number = random.randint(lowest_number,highest_number)
print("WELCOME TO PYTHON GUESSING GAME ! ")
print()
print(f"-----------ENTER A RANDOM NUMBER BETWEEN {lowest_number} - {highest_number}----------- ")

while is_running:
    print()
    guess = input("Enter your Guess ! ")
    if guess.isdigit():
        guesses+=1
        guess = int(guess)

        if guess > highest_number or guess < lowest_number:
            print("!!!!!!!")
            print("YOUR NUMBER IS OUT OF RANGE")
            print(f"-----------ENTER A RANDOM NUMBER BETWEEN {lowest_number} - {highest_number}----------- ")

        elif guess > number:
            print(f"{guess} is to high to be true")

        elif guess < number :
            print(f"{guess} why think so low ? dream big!....thing big")
        else:
            print("BINGO ! YOU HAVE GUESSED THE RIGHT NUMBER")
            break


    else:
        print(f"You have'nt selected from {lowest_number} to {highest_number}")
        print(f"-----------ENTER A RANDOM NUMBER BETWEEN {lowest_number} - {highest_number}----------- ")

print(f"it takes courage to guess thing right , it takes you {guesses} guesses to think right")
