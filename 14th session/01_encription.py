import random 
import string

# !@#$%^&*()_+?><":|}{ } `~1234567890-=\][';.,/] qwertyuioplkjhgfdsazxcvbnm"
# instead to writing all of that we can import throung -
chars = string.punctuation + string.ascii_letters + string.digits + " "
print(chars)

# converting one long string into list through typecasting
chars = list(chars) # typecasting string to list
print(chars)
