import sys
from PyQt5.QtWidgets import QApplication , QMainWindow , QPushButton , QLineEdit

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,250,600,600)
        self.line_edit = QLineEdit(self)
        self.button_name = QPushButton("Submit" , self)
        self.initUI()


    def initUI(self):
        self.line_edit.setGeometry(10,10,200,40)
        self.button_name.setGeometry(210,10,100,40)
        self.line_edit.setStyleSheet("font-size: 25px ;"
                                     "font-family: Arial")
        self.button_name.setStyleSheet("font-size: 25px ;"
                                             "font-family: Arial")
        self.line_edit.setPlaceholderText("Enter your name")  # box ke andar text likhna ho toh

        self.button_name.clicked.connect(self.submit)  # to connect

    def submit(self):
        text = self.line_edit.text()  # line_edit wala box ke andar wala text ko .text krke access kr sakte hai
        print(f"hello {text}")    

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys,exit(app.exec_())

main()    
