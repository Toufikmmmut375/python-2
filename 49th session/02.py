import sys
from PyQt5.QtWidgets import QApplication , QWidget , QLabel,QPushButton , QVBoxLayout , QHBoxLayout
from PyQt5.QtCore import Qt , QTimer , QTime


class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.time = QTime(0,0,0,0) # create a time object
        self.time_label = QLabel("00:00:00:00" ,self)
        self.start_button = QPushButton("Start" , self)
        self.stop_button = QPushButton("Stop" , self)
        self.reset_button = QPushButton("Reset" , self) 
        self.timer = QTimer(self)  # need a timer to emit a signal at a given interval
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Stopwatch")

        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)

        self.setLayout(vbox)

        self.time_label.setAlignment(Qt.AlignCenter)



        hbox = QHBoxLayout()

        hbox.addWidget(self.start_button)
        hbox.addWidget(self.stop_button)
        hbox.addWidget(self.reset_button)

        vbox.addLayout(hbox)


        self.setStyleSheet("""
                 QPushButton , QLabel{
                 padding: 20px;
                 font-weight: bold;
                 
             }
             
             
             QPushButton{
                 font-size: 50px;
             }
             QLabel{
                
                 border: 30px solid black;
                 font-size: 120px;
                 color: hsl(98, 86%, 88%);
                 background-color: hsl(244, 79%, 29%)
                 border-radius: 20px;
                 
                 
                 
             }
        """)
        




    def start(self):
        pass

    def stop(self):
        pass

    def reset(self):
        pass

    def format_time(self,time):
        pass

    def update_display(self):
        pass

if __name__ =="__main__":
    app = QApplication(sys.argv)
    stopwatch = Stopwatch()
    stopwatch.show()
    sys.exit(app.exec_())