class Library :  
    def __init__(self,name):
        self.name=name
        self.books = []

    def add_books(self,book):   # book is object   ******************************** # kind of variable jiske andar teeno book object hai
        self.books.append(book)      # self.books is an empty list for now

    def list_books(self):
        return [f"{book.title} by {book.author}" for book in self.books]   # list comprehension
class Book:    
    def __init__(self,title,author):  
        self.title = title
        self.author=author


library = Library("New york public library")
book_1 = Book("Crime and punishment" ,  "Fyodor Dostoevsky")
book_2 = Book("The silent patient" ,  "Alex Michaelides")
book_3 = Book("Harry potter .....", "J.K ROWLING")

# 1. to proceed with aggregation , we can create an attribute within the constructor of library
# 2. need a way to add the book objects to the list , (method) -define a methoad to add books object to the list

library.add_books(book_1)
library.add_books(book_2)
library.add_books(book_3)


# to print all the books in the library , we can create another method 




print(library.name)
print(library.list_books())

for book in library.list_books():
    print(book)


"""def list_books(self):

    result = []

    for book in self.books:
        result.append(
            f"{book.title} by {book.author}"
        )

    return result """ # this is the meaning of list comprehension begginers    

# this is what aggregation is - it represents a relationship where one object contains references (library)to one or more independent object (books) , also they can exist without each other