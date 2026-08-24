# for allignemt of the text :-

import sys
from PyQt5.QtWidgets import QApplication , QMainWindow  , QLabel #****
from PyQt5.QtGui import QIcon
from PyQt5.QtGui import QFont  # ***** used for fonts
from PyQt5.QtCore import Qt  # the class of Qt is used for allignments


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


#       label.setAlignment(Qt.AlignTop)  # VERTICALLY TOP
#       label.setAlignment(Qt.AlignBottom)  # VERTICALLY BOTTOM
#       label.setAlignment(Qt.AlignVCenter)  # VERTICALLY CENTER

#       label.setAlignment(Qt.AlignRight)  # HORIZONTALLY RIGHT
#       label.setAlignment(Qt.AlignLeft)   # HORIZONTALLY LEFT
#       label.setAlignment(Qt.AlignCenter)   # HORIZONTALLY CENTER

# COMBINE -->
#       label.setAlignment(Qt.AlignCenter | Qt.AlignTop)    # CENTER AND TOP
#       label.setAlignment(Qt.AlignCenter | Qt.AlignVCenter) # center AND CENTER
        label.setAlignment(Qt.AlignCenter) # TRICK FOR CENTER AND CENTER



def main():
    app = QApplication(sys.argv) # (sys.argv)
    window = MainWindow() # Wndow object
    window.show()
    sys.exit(app.exec_()) # **********


main()   