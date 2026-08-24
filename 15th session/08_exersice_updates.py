import time
def count(end, start=0, ): # def count(start=0, end): not right is calling is 10 neeche
    for x in range (start,end+1):# +1 due to last is exclusive 
        print(x)
        time.sleep(1)

    print("end")
count(10)
count(10,5)# starts from 5 and goes upto 10