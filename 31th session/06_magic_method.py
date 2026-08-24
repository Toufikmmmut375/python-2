class Book:
    def __init__(self,title,author,no_pages):  # magic method
        self.title=title
        self.author=author
        self.no_pages=no_pages

    def __str__(self):   # we can return the strimng representation of the object when we print it directly to the console
        return f"  '{self.title}' by {self.author}"


    def __eq__(self,other):# used to compare two objects  # other is the second object we are comparing it to
        return self.title == other.title and self.author == other.author #  it will give a Boolean value



    
book_1 = Book("The Hobbit" , "J.R.R Tolkein" , 333)
book_2 = Book("Harry Potter and the Half Blood Prince" , "J.K Rowling" , 275)
book_3 = Book("Crime and Punishment" , "Fyodor Dostoevsky" , 465)
book_4 = Book("The Hobbit" , "J.R.R Tolkein" , 333)
book_5 = Book("The Hobbit" , "J.R.R Tolkein" , 300)



print(book_1)
print(book_2)
print(book_3)

# to check if the objects are equal or not use (__eq__)

print(book_3 == book_1)  # self is book_3 and other is book_1
print(book_4 == book_1)  # self is book_4 and other is book_1  / o/p is True
print(book_1 == book_5)  # self is book_1 and other is book_5  /  o/p is True

# no_page is different still the answer is true


# Now , 
print(book_1<book_4)  # o/p is -> TypeError: '<' not supported between instances of 'Book' and 'Book'

# we can't use less than on two objects , but we coustomise them using (__lt__) dunder lessthan 