def walk(steps):
    if steps == 0:
        return     # TO exit a function
    walk(steps - 1)
    print(f" step no. {steps}")
    
walk(100)    
