# HOW TO CALCULATE EXECUTION TIME IN PYTHON
import time 

start_time = time.perf_counter()   # performance counter method --> will return an arbitary point in time

# CODE GOES HERE 
for i in range(10000000):
    pass    

end_time = time.perf_counter()

elapsed_time = end_time - start_time # how much time has passed

print(f"The elapsed time is {elapsed_time :.2f} seconds")   # 3.9999940781854093e-07 seconds