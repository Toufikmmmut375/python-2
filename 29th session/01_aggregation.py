#Aggregation - represents a relationship where one onject (the whole) act as container
#            - contains reference to one or more INDEPENDENT object (the parts)
# one object act as a container (the whole) and can contain other onject (the others)

class Library :  # act as a container
    def __init__(self,name):
        self.name=name

class Book:     # act as an independent object  , will be creting book objects which we will add to oor library object , the library object act as a whole (the container) , the book are the independent parts
    def __init__(self,title,author):  # constructor
        self.title = title
        self.author=author

# the library can exist without the books , and the books can exist as well without the library , that the main diifernce between 'aggregation and compositiion'
# these classes are indendent to each other , they can exist without each other

# objects - 
library = Library("New york public library")
book_1 = Book("Crime and punishment" ,  "Fyodor Dostoevsky")
book_2 = Book("The silent patient" ,  "Alex Michaelides")
book_3 = Book("Harry potter .....", "J.K ROWLING")


#print(book_3.title)

# our library and books can run without each other , they are independent to each other

# now in aggregation - the library object will contain the book objects