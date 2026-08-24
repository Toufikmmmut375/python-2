import sys
from PyQt5.QtWidgets import QApplication , QMainWindow , QCheckBox
from PyQt5.QtCore import Qt  # .Qtcore contains non GUI classes

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,500,500)
        self.name_of_checkbox = QCheckBox("DO YOU LIKE FOOD ",self) # self.name_of_checkbox (to make a check box)
        self.initUI()


    def initUI(self):
        self.name_of_checkbox.setGeometry(10,0,500,100)
        self.name_of_checkbox.setStyleSheet("font-size : 30px;"
                                    "font-family: Arial;")
        # TO GET TICKED THE CHECKBOX WHEN WINDOWS WILL OPEN - 
        #self.checkbox.setChecked(True)
        self.name_of_checkbox.setChecked(False)
        self.name_of_checkbox.stateChanged.connect(self.checkbox_chaneged)   #TO CONNECT A SLOT TO SIGANL WE USE- .connect(method/function)

        # NOW WE CAN CONNECT A SIGNAL TO A SLOT

    def checkbox_chaneged(self,state):  # state parameter is provided to us when we interact with our checkbox
        """print(state)""" # if checked state has value of 2 andif unchecked state has a value of 0
        if state == Qt.Checked: # phele wala was also good but for readibility this is good
            print("you like food")
        else :
            print("you do not like food")
        
        # UNCHECK KRNE KE BAAD BHI YOU LIKE FOOD AA RAHA HAI , THIS IS WHERE STATE PARAMETER HELPS



def main():
     app = QApplication(sys.argv)
     window = MainWindow()
     window.show()
     sys.exit(app.exec_())

main()