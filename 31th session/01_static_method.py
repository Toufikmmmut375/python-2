# static method - a 'methoad' that belongs to a class , rather than any object from that class(instance)
#               -  generally used for general utility functions


# Instance method - best for operations 'on instances' 'of the class' (objects)   / methods that belongs to individual objects fromm that class
#static method - best for utility functions that do not need access to class data

# instance method
def get_info(self):
    return f"{self.name} = {self.position}"


# static method - belongs to the class , does not need any object 

@staticmethod
def km_to_miles(kilometer):
    return kilometer * 0.621371