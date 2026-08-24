# nested class - a class defined within another classs
#            class outer:
#               class inner:


# benefits - allows you to logically group classes that are closely related
# encapsulates private details that are not relevant , outside of the outer class
#keeps the namespace clean ; reduces the possibility of naming conflicts

# if we have 2 classes of the same name(employee) , then we can use nested class

class employee:
    print("this is first class")

class employee:
    print("this is second class")    


# what we can do is make 2 class to seperate the two class

class Company:
    class Employee:
      print("this is the first class")

class Non_profit:
    class Employee:
        print("this is 2nd class")

# we can reuse employee class because they have different scope