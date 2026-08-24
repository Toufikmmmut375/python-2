try:
    number = int(input("Enter a number :"))
    print(1/number)  
    # if num  = 0
except ZeroDivisionError:
    print("CAN'T DIVIDE BY ZERO")

except ValueError:
    print("Enter a valid number")

finally:
    print("*****END*****")

    # finally: - this code will always run irrespective of the exception 


# alag alag except and type likhen se accha hai ki 
"""
except Exception:
     print("cyz")"""
# bhi kr sakte hai but it will be better to explain the user , what kind of error/exception is this 

# print(help(Exception))