import sys
from PyQt5.QtWidgets import QApplication , QMainWindow   # QtWidgets
from PyQt5.QtGui import QIcon


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PRACTICE WINDOW")
        self.setGeometry(100,200,600,600)
        self.setWindowIcon(QIcon("icon.jpg"))#self.setWindowIcon("icon.jpg")

def main():
    app = QApplication(sys.argv) # (sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_()) # **********


main()    

