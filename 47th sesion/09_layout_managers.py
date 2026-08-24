# layout managers - vertical , horizontal and grid layouts

import sys
from PyQt5.QtWidgets import (QApplication , QMainWindow , QLabel , QWidget,
                            QVBoxLayout , QHBoxLayout , QGridLayout)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,550,500)
        self.initUI()  # TO INITIALIZE THE USERINTERFACE when we will construct a window object we will call self.initUI
# normally we can't add a layout manager to a MainWindow object | MainWindow widgets have a specific design and layout structure which is incompatible with the layout managers 
    
    def initUI(self):  # ANYTHING FOR THE USER INTERFACE WE WILL DO IT HERE
# what we need to do is create a generic widget , add a layoutmanager to the widget then add that widget to the MainWindow in order to display the layout
        central_widget = QWidget() #QWidget is generic widget | THINK OF IT AS AN EMPTY COUNTAINER
        self.setCentralWidget(central_widget) # self here is main window | Put that widget into the MainWindow
#REMEMBER ->self = MainWindow object | SO THIS MEANS "Set central_widget as the central widget of my MainWindow."

#MainWindow
#     ↓
#central_widget

# when working with widgets methoads we will add our layout managers to our central_widgets --> then central_widget is added to our window

        label1 = QLabel("#1" ,self)
        label2 = QLabel("#2" ,self)
        label3 = QLabel("#3" ,self)
        label4 = QLabel("#4" ,self)
        label5 = QLabel("#5" ,self)


        label1.setStyleSheet("background-color : red;")
        label2.setStyleSheet("background-color : yellow;")
        label3.setStyleSheet("background-color : pink;")
        label4.setStyleSheet("background-color : black;")
        label5.setStyleSheet("background-color : blue;")

# ALL ARE OVERLAPPING ONE ANOTHER - THIS IS WHERE LAYOUT MANAGER COMES IN
        vbox = QVBoxLayout()  # ARRANGE THESE VERTICALLY THIS SAYS | THSI IS THE LAYOUT

        vbox.addWidget(label1)  # vbox is layout manager  | add label1 - #1 and with bg color red vertically then #2 then #3...
        vbox.addWidget(label2)
        vbox.addWidget(label3)
        vbox.addWidget(label4)
        vbox.addWidget(label5)


        central_widget.setLayout(vbox)  # IS IS SAYING- "Central widget, use this VBox layout to arrange your contents." 




def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

main()            

"""main()
 ↓
QApplication(sys.argv)
 ↓
MainWindow()
 ↓
__init__()
 ↓
super().__init__()
 ↓
setGeometry()
 ↓
initUI()
 ↓
QWidget()
 ↓
setCentralWidget()
 ↓
create label1
 ↓
create label2
 ↓
create label3
 ↓
create label4
 ↓
create label5
 ↓
create VBox
 ↓
add label1
 ↓
add label2
 ↓
add label3
 ↓
add label4
 ↓
add label5
 ↓
setLayout()
 ↓
return to main()
 ↓
window.show()
 ↓
app.exec_()
 ↓
GUI stays alive"""