# we will create some employee object that belongs to the company object
class Company:
    class Employee:
        pass

    def __init__(self,company_name): # inside company class
        self.company_name=company_name
        self.employees = []   # attribute of employe , will append employee objects to list of employees


    def add_employee(self,name,position):  #method
        pass    

    def list_employees(self):
        pass


    # to make sure company_names work -

company = Company("Google")


print(company.company_name)  # company_name is attribute  , company is object
