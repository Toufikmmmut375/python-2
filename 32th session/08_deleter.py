class Rectangle:
    def __init__(self,lenght,breadth):
        self._lenght = lenght
        self._breadth=breadth

    @property  # (decorator)
    def lenght(self):
        return f"{self._lenght:.2f} cm"
    @property
    def breadth(self):
        return f"{self._breadth:.2f} cm"


    @lenght.setter
    def lenght(self,new_lenght):
        if new_lenght>0:
            return self._lenght == new_lenght
        else:
            print("the lenght should be greater than zero")

    @breadth.setter
    def breadth(self,new_breadth):
        if new_breadth > 0 :
            return self._breadth == new_breadth
        else:
            print("breadth must be greater than zero ")


    @lenght.deleter
    def lenght(self):
        del self._lenght  
        print("lenght has been deleted")      

    @breadth.deleter
    def breadth(self):
        del self._breadth 
        print("breadth has been deleted")    


rectangle= Rectangle(4,5)

del rectangle.lenght
del rectangle.breadth