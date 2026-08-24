import sys
from PyQt5.QtWidgets import QApplication , QWidget , QLabel , QVBoxLayout # QWidget is a generic widget , will turn our digital clock into its own widget
from PyQt5.QtCore import QTimer, QTime ,Qt # Qt is for alignment


class DigitalClock(QWidget): # INSTEAD OF INHERITING FROM MAINWINDOW WE ARE INHERITING FROM BASE CLASS OF QWIDGET
    def __init__(self):
        super().__init__()
        self.time_label = QLabel(self) # time_label is a variable | we will be adding this label (QLabel) directly to our widget of clock
        self.timer = QTimer(self)
        self.initUI()


    def initUI(self):
        self.setWindowTitle("Digital Clock") 
        self.setGeometry(600,400,300,100)
# NOW WE NEED LAYOUT MANAGER    
        vbox = QVBoxLayout()  # name the layout manager as vbox which is a variable and this will arrange all widgets vertically
        vbox.addWidget(self.time_label)  # this means add my time_label widget inside the vbox layout  
        self.setLayout(vbox) # telling self  that is DigitalClock here , to set the layout /arrange of vbox as layout.  yeh karenge tabhi execute hoga
        
        self.time_label.setAlignment(Qt.AlignCenter)  # to make it in the centre

        self.time_label.setStyleSheet("font-size: 150px;"
                                      "font-family: Arial;"
                                      "color: red;"
    #                                  "backgroud-color: black;"  ee na cholbe
                                                           )
        self.setStyleSheet("background-color: black;")
# TO GET TO UPDATE CLOCK EVERY SECONDS -
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)

        self.update_time()  

    def update_time(self):
        current_time = QTime.currentTime().toString("hh:mm:ss AP")  #QTime class and currentTime method and current_time is local variable | A->ANTI MERIDIUM ; P-> POST MERIDIUM
        self.time_label.setText(current_time)
 
        
if __name__ == "__main__" :
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec_())