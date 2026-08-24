for x in range(1,11):
    print(x,end = "")
print()
# "end" is a keyword argument built in print functions     

#ANOTHER BUILT IN FUNCTION IS --> SEPERATION(sep=" ")
print("1" , "2" , "3" , "4" , "5" , sep="-")

# exersice
def mob_no(char , country_code,first_5_no,last_6_no):
    return f"{char}{country_code}-{first_5_no}{last_6_no}"

mobile_num = mob_no(char="+",country_code="91",first_5_no="79748",last_6_no="84224")
print(mobile_num)
