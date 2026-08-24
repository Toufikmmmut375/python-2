class Employee:
    def __init__(self,name,pay):
   #    self.fname = name , the fname here can be anything else as well
        self.name = name   # but its better to put the same name
        self.pay = pay
        self.email = name + "333" + "@gmail.com"


emp_1 = Employee("tony" , pay=77777)
emp_2 = Employee("jacob" , pay=100000)


print(emp_1.pay)
print(emp_2.name)
print(emp_1.email)
print(emp_2.email)

# these are attributes of our class

print('{} {}'.format(emp_1.name , emp_2.pay))  # ---> to merge two things , could be names first and last and any thing  #****************-


# now we can add methods to the class