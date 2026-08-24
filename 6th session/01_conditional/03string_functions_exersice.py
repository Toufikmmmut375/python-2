# input username should not be more than 12 character
# username should not have spaces
# username must not contain digits

username = input("Enter a username")
lenght = len(username)

if lenght > 12 :
 print("username should not be more than 12 characters")
 
elif not username.find(" ") == -1 :
 print("cant have spaces in the username")

elif username.isalpha() == False: # or if not username.isalpha():
 print("cant have digits on username") # space is not alphabet
 
else :
 print(f"welcome {username} ")

