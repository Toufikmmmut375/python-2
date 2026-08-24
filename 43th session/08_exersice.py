# Create a range of numbers and square all of them with the help of generaotor expression


number = int(input("Enter a number to get the square : "))

squares = (square * square for square in range(1,number+1) )

for pit in squares:
    print(pit)