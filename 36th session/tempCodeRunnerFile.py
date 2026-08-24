def walk(steps):
    if steps == 0:
        return     # TO exit a function
    print(f" step no. {steps}")
    walk(steps - 1)

walk(100)    
