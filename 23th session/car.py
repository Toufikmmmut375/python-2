# class takes a lot of space for better organization we can import 
class Car:
    def __init__(self,model,year,color,for_sale):
        self.model = model # when we get the model we will asign it to the object (self.model)
        self.year = year # = sign ke right side wale is attributes
        self.color= color
        self.for_sale = for_sale


        # now methods
    def drive(self):
            print(f"you drive the {self.color} {self.model}")


    def stop(self):
            print(f"you stop the {self.color} {self.model}")    

    def describe(self):
          print(f"{self.year} {self.color} {self.model}")        






     