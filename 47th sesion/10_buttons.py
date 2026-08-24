import sys
from PyQt5.QtWidgets import QApplication , QMainWindow , QPushButton , QLabel 


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,500,500)
        self.initUI()

    def initUI(self):
        button = QPushButton("Click me ",self)  # normally when creating widgets we prefeix it with self --. self.button | without self we are delaring a local variable | in local variable we are calling the constructor QPushButton()
        button.setGeometry(150,200,200,100)
        button.setStyleSheet("font-size :30px;")
        button.clicked.connect(self.on_click)  # we have to connect signal and slot(action - connect) for our button(signal.coonect(slot))
# a signal is embedded when a widget is interacted with
# we have our button we are going to connect our button to a function , we have to define a function
    def on_click(self):
        print("button clicked")
             

        
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


main()