import sys

from PyQt5.QtWidgets import QApplication , QMainWindow
from PyQt5.QtGui import QIcon #*****************

class Mainwindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MY GUI") #*********************
        self.setGeometry(700,300,500,500)   #self.setGeometry(x,y,width,height)
        self.setWindowIcon(QIcon("icon.jpg"))
def main():
    app = QApplication(sys.argv)
    window = Mainwindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
