# WHEN A FUNCTION ACCEPTS A ARGUMENT / PARAMETER


import threading
import time

def walk_dog(name):
    time.sleep(8)  # 8 sec rukega then print hoga
    print(f"you have walk {name}")


def take_out_trash():
    time.sleep(2)
    print("trash has been taken out")

def get_mail():
    time.sleep(4)
    print("mail has been recived")        


# chore object is going to contain a thread | accesing the threading module , call the constructor (Thread)  , pass a keyword agrument (target = "what first we have to do")
chore_1 = threading.Thread(target= walk_dog, args= ("sheru",)) # will send this function a tuple | since there is single element in the tuple so have to end it with ','
chore_1.start() # to start this thread


chore_2 = threading.Thread(target=take_out_trash)
chore_2.start()

chore_3 = threading.Thread(target=get_mail)
chore_3.start()


chore_1.join()
chore_2.join()
chore_3.join() # .join() help let these threads complete before executing anything else

print("all chores are complete")