# membership operators - used to test whether a value or valiable is found in a sequence 
#                      (string,list,tuples,set,or dictionary)
#                      1. in
#                      2. not in

# in --> gives a boolean value ()

word = "apple"
letter = input("ENTER THE SECRET WORD")

if letter in word:
    print(f"{letter} is in the word")

else:
    print(f"{letter} is not in the word")


shopping_lists = {"hair oil","biscuits" , "rice" , " pulses"}
shopping_list = input("Enter the item")
if shopping_list not in shopping_lists:
    print(f"{shopping_list} is not in the list")

else:
    print(f"{shopping_list} is in the list")



# dictionary
grades = {"spongebob" : "A",
          "henry" : "B",
          "ferb":"C",
          "kai":"F"}
student = input("enter the name of the student : ")
if student in grades:
    print(f"{student} has a grade of {grades.get(student)}")
    print(f"{student} has a grade of {grades[student]}") # both are same
else:
    print(f"{student} is not found in the records")


email = input("enter the email : ")
if "@" in email and "." in email:
    print("valid email")
else:
    print("invalid email")    