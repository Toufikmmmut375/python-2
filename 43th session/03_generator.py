# instead of return -->  yeild --> pause the function , return a value , then resume the function again

def count_to(n):
    count = 1
    while count <=n:
        yield count # pause the function --> return the value --> resumes the function again
        count+=1                                              
              




number = int(input("Enter a number  to count upto : "))  # 5  
                       #                                      
for n in count_to(number): # 5                                                                                             
    print(n)