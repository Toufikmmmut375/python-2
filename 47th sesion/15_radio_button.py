import sys 
from PyQt5.QtWidgets import QApplication , QMainWindow , QRadioButton


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,500,500)
        self.radio1 = QRadioButton("Visa" , self)
        self.radio2 = QRadioButton("Mastercard" , self)
        self.radio3 = QRadioButton("UPI" , self)
        self.radio4 = QRadioButton("Giftcard" , self) 
        self.initUI()

    def initUI(self):
        self.radio1.setGeometry(0,0,300,50)
        self.radio2.setGeometry(0,50,300,50)
        self.radio3.setGeometry(0,100,300,50)
        self.radio4.setGeometry(0,150,300,50)

        self.setStyleSheet("QRadioButton{"     # QRadioButton is a selector | we can apply css like properties to an entire grp of widgets
                           "font-size: 30px;"
                           "font-family: Arail;"
                           "padding: 10px"
                           "}") 
       



def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

main()


# THE RADIO BUTTON --> WE CAN SELECT ONLY ONE OPTION UNTIL AND  UNLESS WE SPECIFICLLY 
# CHOSSES TO DO SOMETHING ELSE