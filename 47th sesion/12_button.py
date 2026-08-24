import sys
from PyQt5.QtWidgets import QApplication , QMainWindow , QPushButton , QLabel

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(750,300,500,500)
        self.label = QLabel("hello",self)
        self.initUI()
        

    def initUI(self):
        self.button = QPushButton("click me ! ",self)
        self.button.setGeometry(150,200,200,100)
        self.button.setStyleSheet("font-size : 30px ;")
        self.button.clicked.connect(self.click)

        self.label.setGeometry(150,300,200,100)
        self.label.setStyleSheet("font-size: 30px ;")


    def click(self):
        print("clicked") 
        self.button.setText("clicked")   # after clicking ky likh ke aaega
        self.button.setDisabled(True)  # to disable button when clicked 
        self.label.setText("BYE !")  # after click text change ky hoga

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())        


main()    