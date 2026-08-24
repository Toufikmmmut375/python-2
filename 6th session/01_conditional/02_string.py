name = input('Enter your name')
lenght = len(name)
print(lenght)
#----------------------------
find = name.find("u") # tells us the first occuerence of any letter(sabse pheli bar kab aaya letter)
space =name.find(" ") # first position of a space
print(find)
print(space)
# to find last occurence of any letter(sabse last mai kb aaya letter) 
place = input("Enter any places")
result = place.rfind("n")
print(result)
#-------------------------------------
#capitalization
#to capitalized one word of the string use -
thing = input("enter any thing ")
c = thing.capitalize()
print(c)
#to capitalized whole letter use -
animal = input("enter any animal")
C = animal.upper()
print(C)
#----------------------
name_2 = input("name")
result_2 = name_2.lower()
print(result_2)
#---------------
#To know if string contains any digits in boolean form
book = input("enter any book")
buk = book.isdigit()
print(buk)
#if there are only alphabets - false
# if there are mix alphabets and numbers - false
# if there is only numbers - true
#it will give a string value
#---------------------------------------
print(input("enter").isalpha())
#toufik ulla khan as input will give false , since it has space and space is not a alphabet

#--------------------------------------------------------
print(input("enter any phone number").count("9"))
# to replace - (imp)
phone = input("enter any phone number ")
revised = phone.replace("9" , "0")
print(revised)