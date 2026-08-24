class Phone :
    def __init__(self,model,color,year,battery,camera,for_sale):
        self.model = model
        self.color = color
        self.year = year
        self.battery = battery
        self.camera = camera
        self.for_sale = for_sale

    def turn_on(self):
        print("trurning on....")
        print(f"turning on the {self.color} {self.model} phone")    


phone_1 = Phone("Readmi Real 7" , "Black" , 2025 , "6000mAh" , "60MP" , True)
phone_2 = Phone("SAMSUNG" , "GREY" , 2026 , "6000mAh" , "120MP" , True)
phone_3 = Phone("IPHONE" , "WHITE" , 2026 , "7000mAh" , "180MP" , True)


print(phone_1.model)

phone_1.turn_on()


