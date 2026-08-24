class Book:
    def __init__(self,title,author,no_pages):  # magic method
        self.title=title
        self.author=author
        self.no_pages=no_pages

    def __str__(self):   # we can return the strimng representation of the object when we print it directly to the console
        return f"  '{self.title}' by {self.author}"


    def __eq__(self,other):# used to compare two objects  # other is the second object we are comparing it to
        return self.title == other.title and self.author == other.author #  it will give a Boolean value

    def __lt__(self,other):
        return self.no_pages < other.no_pages  # give boolean value in this case if 1st book on comparision is less than the other 2nd one it will give true else false
#       agr book_4 is less than book_1 is will give true
    
    def __gt__(self,other):
        return self.no_pages > other.no_pages


    def __add__(self,other):
        return f"{self.no_pages + other.no_pages} pages"

    def __sub__(self,other):
        return f"{self.no_pages - other.no_pages} pages"

    def __contains__(self,keywords):
        return keywords in self.title or keywords in self.author

    def __getitem__(self,key):
        if key == "title":
            return self.title

        elif key == "author":
            return self.author

        else :
            return f"key '{key}' not found"


book_1 = Book("The Hobbit" , "J.R.R Tolkein" , 333)
book_2 = Book("Harry Potter and the Half Blood Prince" , "J.K Rowling" , 275)
book_3 = Book("Crime and Punishment" , "Fyodor Dostoevsky" , 465)
book_4 = Book("The Hobbit" , "J.R.R Tolkein" , 333)
book_5 = Book("The Hobbit" , "J.R.R Tolkein" , 300)



print(book_1['author'])
print(book_1['no_pages']) # o/p will be none since it is not difined in the method

print(book_1['character'])


print(book_1.author)