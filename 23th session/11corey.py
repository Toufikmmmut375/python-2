class Employee:
    def __init__(self,name,role,pay):   #def __init__(self,name,role,pay,gmail): this is wrong since we are generating gmail automatically so agr parameter idhar define kr diya toh obj mai bhi krna padega
        self.name=name
        self.role=role
        self.pay=pay
        self.gmail=name + "465" + "@gmail.com"


    def detail(self):
        return '{} - {} - {} - {}'.format(self.name , self.role , self.pay , self.gmail)    

emp_1=Employee("john" ,"Manager" , "100000 rs"   )    # mail ke liye define krne ki zarurat he nahi
emp_2=Employee("jason" ,"intern" , "1000 rs"  )
emp_3=Employee("jonathan" ,"devloper" , "135000 rs"  )

print(emp_1.detail())
print(Employee.detail(emp_1))

