class Book:
    def __init__(self,title,author,no_pages):  # magic method
        self.title=title
        self.author=author
        self.no_pages=no_pages

    def __str__(self):   # we can return the strimng representation of the object when we print it directly to the console
        return f"  '{self.title}' by {self.author}"

book_1 = Book("The Hobbit" , "J.R.R Tolkein" , 333)
book_2 = Book("Harry Potter and the Half Blood Prince" , "J.K Rowling" , 275)
book_3 = Book("Crime and Punishment" , "Fyodor Dostoevsky" , 465)
book_4 = Book("The Hobbit" , "J.R.R Tolkein" , 333)



print(book_1)
print(book_2)
print(book_3)


# now its printing the title followed by the author


# we can see if the two onjects are similar or not

print(book_3 == book_1)  # o/p will be false
print(book_1 == book_4)  # stil it is false


# for that we are going to use (__eq__)