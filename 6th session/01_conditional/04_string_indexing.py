# indexing- accesing element of a sequence using [] (indexing operator)
# [start: end: step:]
# string ke anadr wale elements ko access kr sakte hai
#               0123456789.... 
#               ||||||||||              
credit_number = "234-4443-26188"  # has to be a string (must)
print(credit_number[0]) 
# firt four numbers -
print(credit_number[0:4]) # start index is inclusive and end index is exclusive.
# print(credit_number[0:4]) = print(credit_number[:4])
print(credit_number[:9]) # starting till 9
print(credit_number[5:]) # 5 till end
print(credit_number[-1]) # for last number
print(credit_number[-4]) 
# step
# it counts characters and skip other

# print(credit_number[::]) --> this mean star till end
print(credit_number[::2]) # it count from start till end and skip 2 charcters (print every second charcter) (2 ka table)
print(credit_number[::3]) # 3 ka table 
















