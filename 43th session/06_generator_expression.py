
number = int(input("Enter a number to count upto : ")) #/ int-because generally user input is an string 
# object name - counter
counter = (count for count in range(1,number+1))

# the object is iterable -

for lion in counter:
    print(lion)




# 