# keyword arguments - arguments preceded by an identifier
#                   - help in readibility
#                   - order of arguments doesnt matter
#                   - 1. positional , 2. default ,3. keyword , 4.arbitary

# positional arguments
def hello(greetings,title,firt_name,last_name):
    print(f"{greetings} {title} {firt_name} {last_name}")

hello("hello" , "MR" , "toufik" , "khan")


# keyword arguments
def hello(greetings,title,firt_name,last_name):
    print(f"{greetings} {title} {firt_name} {last_name}")

hello("hello" , title = "MR" , firt_name="toufik" , last_name="khan")
# but
#hello( title = "MR" , firt_name="toufik" , last_name="khan","hello") # if we use positional and keyword arguments together then we have to make priority - >position args first then keyword args
hello("whats up !","MR",last_name="white" ,firt_name="walter") # order doesnt matter.
