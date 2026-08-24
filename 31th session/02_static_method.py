class Employee :
        def __init__(self,name,position):
            self.name= name
            self.position=position

        # instance methoad - as it takes self as its parameter
        def get_info(self):
            return f"{self.name} = {self.position}"   



        @staticmethod   #does not required object
        def is_valid_position(position):
            valid_positions = ["Manager" , "developer" , "analyst" , "bank officer"]
            return position in valid_positions


print(Employee.is_valid_position("youtuber"))


# to call the instance method  
emp_1 = Employee("bob" , "painter")
emp_2 = Employee("steph" , "backetballplayer")


print(emp_1.get_info())
