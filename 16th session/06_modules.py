# module  = a file containing code you want to include in your program 
#         = use 'import'  to include a module (build-in or your own)
#         = useful to break up a large program resuable seperate files

# TO KNOW ABOUT ALL THE MODULES 
#print(help("modules"))
#print(help("math"))


# Different ways to use modules 
# 1-
import math
print(math.pi)

# 2-
import math as m  #(can be used when module name is ver big)
print(m.e)

# 3-
from math import pi
print(pi)

# instead of using from method -
import math
a,b,c,d,e = 1,2,3,4,5 # a=1,b=2,c=3....

print(math.e ** a) # e to the power 1
print(math.e ** b) # e to the power 2 
print(math.e ** c) # e to the power 3  
print(math.e ** d) # e to the power 4
print(math.e ** e) # e to the power 5



