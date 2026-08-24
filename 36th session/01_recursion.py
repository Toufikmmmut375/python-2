# recursion - a function that calls itself from within
#           - helps to visualize a complte problem into basics steps
#           - which can be solved more easily iteratively or recursively


# ITERATIVE - 


def walk(steps):
    for step in range(steps):
       print(step)

walk(3)

# O/P - IS 3 , 3 , 3
print()
def walk(steps):
    for step in range(0,steps):
       print(step)

walk(3)

# O/P - 0,1,2

print()

def walk(steps):
    for step in range(1,steps+1):
       print(step)

walk(3)       

print()

# RECURSION

def walk(steps):
    if steps == 0:
        return
    walk(steps - 1)
    print(steps)

walk(3)    