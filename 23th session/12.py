class Employee:
    def __init__(self,name,role,pay):   #def __init__(self,name,role,pay,gmail): this is wrong since we are generating gmail automatically so agr parameter idhar define kr diya toh obj mai bhi krna padega
        self.name=name
        self.role=role
        self.pay=pay
        self.gmail=name + "465" + "@gmail.com"


    def detail(self):
        return '{} - {} - {} - {}'.format(self.name , self.role , self.pay , self.gmail) 
        

    def give_raise(self):
        self.pay = int(self.pay * 1.04)  # updating the raise


   

emp_1=Employee("john" ,"Manager" , 100000    )    # mail ke liye define krne ki zarurat he nahi
emp_2=Employee("jason" ,"intern" , 1000   )
emp_3=Employee("jonathan" ,"devloper" , 135000   )


print(emp_1.pay) # before raise     #  <----
emp_1.give_raise()                  #      | --> these two are same but one is after and one is before raise
print(emp_1.pay) # after raise      #  <----   



# what will we do if we want to know by how much is the raise or what if we want to change the raise value to something else ?
# this is where class variable comes in