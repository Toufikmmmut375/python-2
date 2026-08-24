import sys 
from PyQt5.QtWidgets import QApplication , QMainWindow , QRadioButton , QButtonGroup


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,500,500)
        self.radio1 = QRadioButton("Visa" , self)
        self.radio2 = QRadioButton("Mastercard" , self)
        self.radio3 = QRadioButton("UPI" , self)
        self.radio4 = QRadioButton("Giftcard" , self) 
        self.radio5 = QRadioButton("Instore" , self)   # two new butons has been made 
        self.radio6 = QRadioButton("Online" , self) 
# we have to make two button groups 
        self.name_button_grp_1 = QButtonGroup(self)  # self--.to set  the parent widget to be the window
        self.name_button_grp_2 = QButtonGroup(self)
        self.initUI()

    def initUI(self):
        self.radio1.setGeometry(0,0,300,50)
        self.radio2.setGeometry(0,50,300,50)
        self.radio3.setGeometry(0,100,300,50)
        self.radio4.setGeometry(0,150,300,50)
        self.radio5.setGeometry(0,200,300,50)
        self.radio6.setGeometry(0,250,300,50)

        # adding different buttons among the two gropus
        
        self.name_button_grp_1.addButton(self.radio1)
        self.name_button_grp_1.addButton(self.radio2)
        self.name_button_grp_1.addButton(self.radio3)
        self.name_button_grp_1.addButton(self.radio4)
        self.name_button_grp_2.addButton(self.radio5)
        self.name_button_grp_2.addButton(self.radio6)




        self.setStyleSheet("QRadioButton{"     # QRadioButton is a selector | we can apply css like properties to an entire grp of widgets
                           "font-size: 30px;"
                           "font-family: Arail;"
                           "padding: 10px"
                           "}") 


        self.radio1.toggled.connect(self.radio_button_changed) # siganl is toggled
        self.radio2.toggled.connect(self.radio_button_changed)
        self.radio3.toggled.connect(self.radio_button_changed)
        self.radio4.toggled.connect(self.radio_button_changed)
        self.radio5.toggled.connect(self.radio_button_changed)
        self.radio6.toggled.connect(self.radio_button_changed)
  

    def radio_button_changed(self):
        radio_button = self.sender()  # which radio button has send the toggled signal  | local button (radio_button)  is created to store the radiobutton (self.sender()) | The sender() method is going to send the widget that send the signal
        if radio_button.isChecked():  # this will return boolean 
            print(f"{radio_button.text()} is selected")
        




def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

main()