class Employee:

    raise_amount = 1.7   # class variable

    def __init__(self,name,role,pay):   #def __init__(self,name,role,pay,gmail): this is wrong since we are generating gmail automatically so agr parameter idhar define kr diya toh obj mai bhi krna padega
        self.name=name
        self.role=role
        self.pay=pay
        self.gmail=name + "465" + "@gmail.com"


    def detail(self):
        return '{} - {} - {} - {}'.format(self.name , self.role , self.pay , self.gmail) 
        

    def give_raise(self):
        self.pay = int(self.pay * Employee.raise_amount )  # (self.pay * raise_amount) will be wrong as to access the class variable we need to access it through the class or an instance of the class
      # self.pay = int(self.pay * self.raise_amount )   both are same 

   

emp_1=Employee("john" ,"Manager" , 100000    )    # mail ke liye define krne ki zarurat he nahi
emp_2=Employee("jason" ,"intern" , 1000   )
emp_3=Employee("jonathan" ,"devloper" , 135000   )



print(f" Before Raise : {emp_1.pay}")
emp_1.give_raise()
print(f" After Raise :{emp_1.pay}")


#       self.pay = int(self.pay * Employee.raise_amount )  
      # self.pay = int(self.pay * self.raise_amount ) 


# why these two are same?
print(Employee.raise_amount)
print(emp_1.raise_amount)
print(emp_2.raise_amount)      
print(emp_3.raise_amount)      

# all of these output are same 1.7 


# agr instances (emp_1 , emp_2...) ke through raise_amount ko access karenge toh 
# py dekhega ki instances mai raise_amount ka attribute hai ki nahi ,
# agr nahi rahega toh phir class ka dekhega attribute hai ki nahi
# jaise upr instances doesnt have raise_amount ka attribute so then it goes to the class 
# to see ki raise_amount ka attribute hai ya nahi

# to find konse attribute mai ky value dega -

print(emp_1.__dict__)   # it does not have a attribute of raise amount 
print(Employee.__dict__) # it has a attribute of raise amount , and this is the value our instance see when we access our raise_amount through instances



#############################################################
Employee.raise_amount = 1.5


print(Employee.raise_amount)
print(emp_1.raise_amount)
print(emp_2.raise_amount)      
print(emp_3.raise_amount) 

# now , it has chances the raise_amount for the class and for all the instances

print()

####################################################

# what will happen? if we change the raise_amount for only one instances ?

emp_1.raise_amount = 1.2


print(emp_1.raise_amount)
print(emp_2.raise_amount)      
print(emp_3.raise_amount)

# it changes the amount for emp_1 only

# now if we see the attributes values from the dict -->

print(emp_1.__dict__)

# it will show the raise_amount attribute