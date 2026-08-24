# for mofifying 'class varibale'
class Student:

    passing_year =2028
    num_student = 0
    def __init__(self,name,age):
        self.name = name
        self.age = age
        Student.num_student +=1 # for modifying 'class variable'
student_1 = Student("bob" , 30)
student_2 = Student("tom" , 19)


#print(Student.num_student)  # counting number of students

print(f"the class of {Student.passing_year} has {Student.num_student} students")
print(student_1.name)
print(student_2.name)





    