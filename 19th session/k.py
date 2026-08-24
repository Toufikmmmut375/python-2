# if want digit only 16 numbers in credit_card_number
sum_odd_digits = 0
sum_even_digits = 0
total = 0

credit_card_number = input("Enter a valid credit card number: ")

credit_card_number = credit_card_number.replace("-", "")
credit_card_number = credit_card_number.replace(" ", "")

if len(credit_card_number) != 16 or not credit_card_number.isdigit():
    print("Invalid card number. It must contain exactly 16 digits.")
else:
    print("Valid format:", credit_card_number)







# step 1 
sum_odd_digits = 0
sum_even_digits = 0
total = 0 
credit_card_number = input("Enter a valid credit card number")
credit_card_number = credit_card_number.replace("-" , "")
credit_card_number = credit_card_number.replace(" " , "")
credit_card_number = reversed(credit_card_number) # reversed() returns a reverse iterator, not a string, so printing it shows something like <reversed object at ...>.
# If you want to use reversed(), convert the result back to a string-
credit_card_number = ''.join(reversed(credit_card_number))
print(credit_card_number)

print(credit_card_number)

