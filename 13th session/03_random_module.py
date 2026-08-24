import random
#print(help(random))


# FOR A RANDOM WHOLE NUMBER 

print(random.randint(1,6)) # between 1 and 6 inclusive
low = 1
high = 100
number = random.randint(low,high)
print(number)

# FOR A RANDOM FLOATING POINT NUMBER
floating_num = random.random()
print(floating_num)


# SELECTION FROM A LIST/TUPEL/SET 
#NOTE - Good for Games !
options = ("rock","paper","scissors")
option = random.choice(options)
print(option)

# TO SHUFFEL A SEQUENCE :-
cards = ["2","3","4","5","6","7","8","9","K","Q","J"]
random.shuffle(cards)
print(cards)
