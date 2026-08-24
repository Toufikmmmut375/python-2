# area of circle
import math
radius = float(input("enter the radius\n"))
area = math.pi * radius * radius # instead of this pow(radius,2)
print(f"the area of the circle with radius {radius} is {round(area,2)} msq")