# luh algorithm -
# 1. Remove any '-' or ' '
# 2. Add all digits in the odd places from right to left
# 3. Double every second digit from right to left.
#        (If result is a two-digit number,
#        add the two-digit number together to get a single digit.)
# 4. Sum the totals of steps 2 & 3
# 5. If sum is divisible by 10, the credit card # is valid

# step 1 
sum_odd_digits = 0
sum_even_digits = 0
total = 0 
credit_card_number = input("Enter a valid credit card number")
credit_card_number = credit_card_number.replace("-" , "")
credit_card_number = credit_card_number.replace(" " , "")
credit_card_number = credit_card_number[::-1] # num is reversed
#print(credit_card_number)


# step 2
for x in credit_card_number[::2]:
    #print(x)
    sum_odd_digits += int(x)
#print(sum_odd_digits)

# step 3
for y in credit_card_number[1::2]: # even numbers [1 and 2 is index position]
   y = int(y) * 2 # the heightest number can be only 18 (double of 9)
   if y >= 10:
       sum_even_digits += (1+(y%10)) # if even number is in double digit let suppose 18 then --> add 1+8  , 14 ka 1+4 , 13 ka 1+3
   else:
       sum_even_digits += y
    
# step 4
total = sum_even_digits + sum_odd_digits
if total % 10 == 0:
   print("Valid ")
else:
    print("invalid")
