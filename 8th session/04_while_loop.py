# or operator
num = int(input("Enter a number between 1 - 10 "))

while num < 1 or num > 10:
    print("your number is invalid :")
    num = int(input("Enter a number between 1 - 10 "))

print(f"you have entered {num}")    



