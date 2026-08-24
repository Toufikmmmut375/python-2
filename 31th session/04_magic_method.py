# Magic method - also called dunder method (double underscore) __init__ , __str__ , __eq__
#              - they are automatically called by many python's built-in operatons.
#              - they allow us to define or coustomize the behaviour of objects

class Book:
    def __init__(self,title,author,no_pages):  # magic method
        self.title=title
        self.author=author
        self.no_pages=no_pages

# when we call the class of Book we are automatically calling (__init__)

#book object

book_1 = Book("The Hobbit" , "J.R.R Tolkein" , 333)
book_2 = Book("Harry Potter and the Half Blood Prince" , "J.K Rowling" , 275)
book_3 = Book("Crime and Punishment" , "Fyodor Dostoevsky" , 465)

# when we call the class of book and pass the argument , we will call the (__init__) method


# what will happen if we print book_1 directly to the concole 

print(book_1) # <__main__.Book object at 0x0000026B9CF76A50>  (Memory adress)

# instead of returning the memory adress , we can coustomise this behaviour -