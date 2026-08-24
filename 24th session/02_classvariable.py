class Student:
    passing_year = 2028 # class variable outside the constructor

    def __init__(self,name,age): # constructor , self refers to the object we are currently working with
        self.name = name
        self.age = age

student_1 = Student("bob",26)
student_2 = Student("ogy",33)        

print(student_1.name)
print(student_1.age)
#print(student_1.passing_year)
print(Student.passing_year)
print()

print(student_2.name)
print(student_2.age)
print(student_2.passing_year)


# if calling a class variable , its better to do it 
# print(Student.passing_year) this way rather than 
# print(student_2.passing_year) way , both is correct and give same output.nut the 1st one is more efficient if calling class variable


