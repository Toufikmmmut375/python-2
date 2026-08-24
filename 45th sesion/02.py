import threading
import time

def walk_dog():
    time.sleep(8)  # 8 sec rukega then print hoga
    print("you have walk the dog")


def take_out_trash():
    time.sleep(2)
    print("trash has been taken out")

def get_mail():
    time.sleep(4)
    print("mail has been recived")        

walk_dog()
take_out_trash()
get_mail()


# simultaneously print hoga phele dog -->trash() --> mail

# these function are running on the same thread (the main thread) 

# we have to complete theses chores in order one by one

# since these are in same thread so when first task will end then another stars , but we cant't do all 
# at the same time