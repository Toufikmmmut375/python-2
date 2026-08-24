import sys
from PyQt5.QtWidgets import QApplication,QMainWindow,QPushButton,QWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,500,500)
        self.initUI()

    def initUI(self):
        button = QPushButton("click me ",self) 
        button.setGeometry(150,200,200,100)
        button.setStyleSheet("font-size :30px;")
        button.clicked.connect(self.click)

    def click(self):
        print("clicked !")
        button.setText("clicked!") # after clicking button ka text badle but hoga nahi because we have not prefix it as self
        
# button ka text nahi badla , since button is considered a local --> button = QPushButton("click me ",self) to our initializer--> initUI
# click function does't recognise what our button is --> to avoid that we have to prefeix the button with self so that it belongs to the main class of window and not the initUI method and now it will work.
# check next file
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

main()    