number = int(input("Enter a number to get the square : "))
# to check if that number is even ior not - 
squares = (square * square for square in range(1,number+1) if square % 2==0  )

for pit in squares:
    print(pit)

    # now only even numbers will egt shown
    