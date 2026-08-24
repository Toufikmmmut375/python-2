import random
words = ("apple","orange","banana","coconut","pineapple")

# ek glt guess key , 2 galt guess toh key 2 and so on...
# dictionary of keys : tuples
hangman_art = {0: ("   ",
                                   "   ",
                                   "   "),
                             1: (" o ",
                                   "   ",
                                   "   "),
                             2: (" o ",
                                   " | ",
                                   "   "),
                             3: (" o ",
                                   "/| ",
                                   "   "),
                             4: (" o ",
                                  "/|\\",
                                   "   "),
                              5: (" o ",
                                   "/|\\",
                                   "/  "),
                              6: (" o ",
                                   "/|\\",
                                   "/ \\")}


#for line in hangman_art[3]:
#    print(line)

def display_man(wrong_gusses):
    for line in hangman_art[wrong_gusses]:
        print(line)
     

def display_hint(hint):
    pass

def display_answers():
    pass
def main():
    #pass
    answer = random.choice(words)
    #print(answer)
    hint = ["_"] * len(answer) # hint is a list
    #print(hint)
    wrong_gusses = 3  # keep track of no wrong guess why?
    gussed_letters = set() # why
    is_running = True
    
    while is_running:
         display_man(wrong_gusses) # calling the function
         display_hint(hint)
         guess= input("Enter a letter ").lower()





if __name__ == "__main__":
    main()
