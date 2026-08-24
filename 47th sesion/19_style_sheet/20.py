# TO MAKE HOVER EFFECT OVER BUTTONS 

import sys
from PyQt5.QtWidgets import QApplication , QMainWindow , QPushButton ,QWidget, QHBoxLayout

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        #self.setGeometry(700,300,500,500) since we are using the layout manager we do'nt need to set the geometry
        self.button1 = QPushButton("#1") # self nahi aaega since we are using layout manager , we dont need to add to self
        self.button2 = QPushButton("#2")
        self.button3 = QPushButton("#3")
        self.initUI()

    def initUI(self):
# ON NORMAL CIRCUMSTANCES WE CANT ADD OUR LAYOUT MANAGER (QHBOXLAYOUT) TO OUR MAINWINDOW WIDGETS
#  QHBoxLayout --> MainWindow nahi jaa sakte  | there is already a specific layout and format available at MainWindow
# QHBoxLayout --> QWidget --> MainWindow | going to add a layout manager widget then , this widget will be added to the main window    
         
         central_widget = QWidget()
         self.setCentralWidget(central_widget)


         hbox = QHBoxLayout()  # horizontal layout banane ke liye

         hbox.addWidget(self.button1)
         hbox.addWidget(self.button2)
         hbox.addWidget(self.button3)

         central_widget.setLayout(hbox)  # setlayout method 
# NOW CSS STYLING
# RATHER THAN ADDING EACH NEW PROPERTIES SEPERATELY WE CAN ADD PROPERTY TO AN ENTIRE CLASS OF WIDGETS (QPushButton)
# IF WE WANT CHANGE A PERTICULAR STYLE AND NOT ALL | WER NEED TO SET AN OBJECT NAME TO EACH OF OUR WIDGET BUTTON
         self.button1.setObjectName("button1") 
         self.button2.setObjectName("button2")       
         self.button3.setObjectName("button3")       
         
        
         self.setStyleSheet("""
             QPushButton{
                  font-size: 40px;
                  font_family: Arial;
                  padding: 15px 75px; 
                  margin: 25px ;              
                  border: 3px solid ; 
                  border-radius: 15px;
             }

             QPushButton#button1{
                   background-color: hsl(0, 100%, 65%);
             }

             QPushButton#button2{
                                background-color: rgb(91, 255, 172);
                          }
             QPushButton#button3{
                                background-color: #4c90ff;
                          }
             QPushButton#button1:hover{
                                background-color: hsl(0, 100%, 85%);
                          }
             
             QPushButton#button2:hover{
                                background-color: rgb(91, 255, 102);
                                       }
             QPushButton#button3:hover{
                                background-color: #1b6ff8;   
                                }
                                """)

# IF WE HAD USE BACKGROUND COLOR ON THE MAIN CLASS OF QPushButton all the color of button will get change        

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

main()