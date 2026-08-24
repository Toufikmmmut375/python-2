# we can accomplish all the task at the same time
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


# chore object is going to contain a thread | accesing the threading module , call the constructor (Thread)  , pass a keyword agrument (target = "what first we have to do")
chore_1 = threading.Thread(target= walk_dog)
chore_1.start() # to start this thread


chore_2 = threading.Thread(target=take_out_trash)
chore_2.start()

chore_3 = threading.Thread(target=get_mail)
chore_3.start()

# O/P WILL BE NOW - 
"""trash has been taken out
mail has been recived
you have walk the dog"""

# first was trash then mail then dog 
# because we are doing it cuncurrently / we are multitasking all at the same time
