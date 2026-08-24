class Foods:
    def __init__(self,name,origin,rate,quantity,avalability):#self
        self.name = name
        self.origin = origin
        self.rate = rate
        self.quantity = quantity
        self.avalability = avalability

    def bring(self):
        if self.avalability == True:
            print(f"bring food {self.name} {self.quantity}")

    def takeaway(self):
        if self.avalability == True:
            print(f"get the {self.name} - {self.quantity} for takeaway")    

    def description(self):
        print(f"{self.name} is from {self.origin}")        



food1 = Foods("Hamburgur" , "Germany" , " 350/-rs" , 1 , True)        