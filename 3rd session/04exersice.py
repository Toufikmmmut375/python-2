import math
# circumference of circle
radius = float(input("Enter the radius of the circle\n"))
circumference = 2 * math.pi * radius
print (circumference)
print(f"The Circumference of the circle with radius {radius} is {round(circumference,2)}") # round upto 2 decimal places
