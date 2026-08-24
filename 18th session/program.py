# now we want to reuse the python logic from the calculator files , 
# it can be done by importing the calculator file
# rather than copying and pasting the function of add and subtract , we can use import 
import calculator

a = 1 
b = 3


print(f"using the calculator module :")
print(f"the sum of {a} and {b} is : {calculator.add(a,b)}")  # caculator se use add wala functionsc
print(f"the sub of {a} and {b} is : {calculator.sub(a,b)}")  # calculator se use sub wala function

# when we run this program , it is running the program of calculator file first and then this code
# which is very wrong

# reason that happened because - when ever you import something in python , you run the entire python module
# p.s - calculator and program is module

# it execute the whole program of the calcultor module , even we dont intended it .
# this is ehere __name__ = __"main"__ comes in handy

# lets go to calculator module and add the dunder line