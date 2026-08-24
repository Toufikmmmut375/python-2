class Employee:

    raise_amount = 1.7   # class variable
    no_employee = 0  #*****************************
    def __init__(self,name,role,pay):   
        self.name=name
        self.role=role
        self.pay=pay
        self.gmail=name + "465" + "@gmail.com"

        Employee.no_employee +=1 ###################


    def detail(self):
        return '{} - {} - {} - {}'.format(self.name , self.role , self.pay , self.gmail) 
        

    def give_raise(self):
        self.pay = int(self.pay * Employee.raise_amount )  

   
print(Employee.no_employee)


emp_1=Employee("john" ,"Manager" , 100000    )    
emp_2=Employee("jason" ,"intern" , 1000   )
emp_3=Employee("jonathan" ,"devloper" , 135000   )



print(Employee.no_employee)



#self.xyz   -->better to use when we want to change or use universely
#classname.xyz