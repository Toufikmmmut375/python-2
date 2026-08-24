import random
game = ("rock","paper","scissors")
is_running = True
while is_running:
    player = None
    computer  = random.choice(game)

    while player not in game: #*****
    
     player = input(f"enter among rock paper scissors : ")
    
    print(f"player : {player}")
    print(f"computer : {computer}")

    if player == "rock" and computer == "paper":
            print("you lose")
    elif player == "paper" and computer == "scissors":
            print("you lose")
    elif player == "scissors" and computer == "rock":
            print("you lose")
    elif player == computer:
            print("draw")
    else :
            print("you win")

                           #    play_agian = input("play again (y/n)")    
                              #if not play_agian == "y" :
                                # is_running = False
          
    if not input("play again ? y/n") == "y":
          is_running = False
          # instead of making a variable  (play_again)        


    