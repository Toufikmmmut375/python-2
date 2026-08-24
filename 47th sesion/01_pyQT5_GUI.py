# GUI - GRAPHICAL USER INTERFACE
#pip install pyQt5 

import sys # system module - provide access to some variable used or maintained by the pytrhon interpreter and to functions that interact
                         # - strongly with the interpreter 

from PyQt5.QtWidgets import QApplication, QMainWindow    # Widget are the building blocks the PyQt5 application

# BOILERPLATE CODE-

# class MainWindow will inherit from the class QMainWindow
class MainWindow(QMainWindow):
# BY INHERIT FROM THE PARENT QMainWindow WE CAN COUSTOMISE OUR OWN WINDOW DISPLAY
    def __init__(self):
        super().__init__()  # if we have to pass arguments to the parent class (QMainWindow)

def main():
     # when we will began this program we will call this function , to begin the application
    app = QApplication(sys.argv)  # sys.argv is an argument passing to QApplication ; sys.argv - by passing in the argument this allows pyqt to process any command line
    # sys.argv explain again
    window = MainWindow()
    window.show() # going to show for a mili second 
    sys.exit(app.exec_()) # sys.exit() - ensures a clean exit of our program without 
                       # passing in arguments app.exec_() (execute)
                       # app.exec_()  waits around for user input and handles events
if __name__ == '__main__': # if we are running this file directly we will call this function
    main()