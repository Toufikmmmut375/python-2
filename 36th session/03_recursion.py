# recursion involves a function calling itself from within

def walk(steps):
    print(f"step no. {steps}")
    walk(steps - 1 )
# maximum recursion repeated !
walk(100)    

# it's printing after zero i.e printing negative-
# which we dont want - for that we need "BASE CONDITION"

