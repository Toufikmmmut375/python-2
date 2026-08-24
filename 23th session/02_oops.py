class Car:
    def __init__(self,model,year,color,for_sale):
        self.model = model # when we get the model we will asign it to the object (self.model)
        self.year = year # = sign ke right side wale is attributes
        self.color= color
        self.for_sale = for_sale


# to construct a object we need a  unique name for this car     

#obj = class(attributes)
car1 = Car("Mustang" , 2024 , "red" , True)
#print(car1)  # o/p is the memory address of the car1 object

# (.)--> is a attribute access operator

print(car1.model)
print(car1.year)
print(car1.for_sale)
print(car1.color)

# now we can reuse this class to create a second car
car2 = Car("bmw" , 2025 , "white" , False)

print(car2.model)
print(car2.year)
print(car2.for_sale)
print(car2.color)