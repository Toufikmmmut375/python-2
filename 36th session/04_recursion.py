# BASE CONDITION IS REQUIRED TO AVOID NEGATIVE COUNTING
def walk(steps):
    if steps == 0:
        return     # TO exit a function
    print(f" step no. {steps}")
    walk(steps - 1)

walk(100)    

# BETTER BUT STILL CONTING BACKWARDS , TO AVOID THAT WE CAN PRINT IT AFTER WE INVOKE THE FUNCTION