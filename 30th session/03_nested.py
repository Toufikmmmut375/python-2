# now make constructor and methods to the employee class

class Company:
    class Employee:
        def __init__(self,name,position):
            self.name=name
            self.position = position


        def get_details(self):
            return f"{self.name} - {self.position}"    

    def __init__(self,company_name): # inside company class
        self.company_name=company_name   # the object company becomes (self = company)
        self.employees = []   # attribute of employe , will append employee objects to list of employees
       #company.employee = [] same as above 
# now creates some employee objects

    def add_employee(self,name,position):  #method
        new_employee =  self.Employee(name,position)            #object   to get access to the Employee class (self.Employee)  
        self.employees.append(new_employee)   #what is the connection of self.Employee and constructor of Employee



    def list_employees(self):
        return [employee.get_details() for employee in self.employees]  # what is company here ?

company = Company("google")
company.add_employee("Eugeine" , "Manager")
company.add_employee("bob" , "cook")


print(company.list_employees())  # what is company here and how it is connected 

for person in company.list_employees():
    print(person)