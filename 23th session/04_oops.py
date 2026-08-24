from car import Car # Car is class


car1 = Car("Mustang" , 2024 , "red" , True)


print(car1.model)
print(car1.year)
print(car1.for_sale)
print(car1.color)

car2 = Car("bmw" , 2025 , "white" , False)

print(car2.model)
print(car2.year)
print(car2.for_sale)
print(car2.color)


car1.drive()