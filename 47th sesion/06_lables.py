# CREATING LABLES (QLabel) --> display text or widgets

import sys
from PyQt5.QtWidgets import QApplication , QMainWindow  , QLabel #****
from PyQt5.QtGui import QIcon
from PyQt5.QtGui import QFont  # ***** used for fonts


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PRACTICE WINDOW")
        self.setGeometry(100,200,600,600)
        self.setWindowIcon(QIcon("icon.jpg"))#self.setWindowIcon("icon.jpg")

        label = QLabel("Hello" , self)  # self belongs to the window object below
# label is an object and QLabel is constructor
        label.setFont(QFont("Arial" , 40))
        label.setGeometry(0,0,500,100)
        label.setStyleSheet("color : blue;"  # # should end with ; and can use hexadecimal values as well  | setStylesheet comes under PyQt5.Widgets
                            "background : yellow;"
                            "font-weight: bold;"
                            "font-style: italic;"
                            "text-decoration: underline;") 

def main():
    app = QApplication(sys.argv) # (sys.argv)
    window = MainWindow() # Wndow object
    window.show()
    sys.exit(app.exec_()) # **********


main()    
