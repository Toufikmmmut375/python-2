import time
def count(start, end):
    for x in range (start,end+1):# +1 due to last is exclusive 
        print(x)
        time.sleep(1)

    print("end")
count(0,10)

