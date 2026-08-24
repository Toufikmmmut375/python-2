# return statement used to end a function
#    and send result back to the caller

def creat_name(first , last):
    first = first.capitalize()
    last = last.capitalize()

    return first + " " + last # kind of function maths wala (returning the data back to where function is invoke)

full_name=creat_name("toufik" , "khan")
print(full_name)