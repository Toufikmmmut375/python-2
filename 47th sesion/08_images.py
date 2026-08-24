import sys
from PyQt5.QtWidgets import QApplication , QMainWindow ,QLabel
from PyQt5.QtGui import QPixmap        # (THE CLASS OF QPIXMAP IS USE FOR HANDLING IMAGES AND PROVIDES FUNCTIONALITY FOR LOADING DISPLAYING MANUOLATING IMAGES )
# APPROCH - ADD AN IMG TO THE LABEL (QLabel) in order to display image | WE WILL LOAD THE IMAGE TO QPIXMAP OBJECT , AND THE QPIXMAP OBJECT TO THE LABEL IN ORDER TO DISPLAY IT
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(0,0,500,500)
#******************************************************************************************
        label = QLabel(self) # self belong to the window object which will be our parent widget
        label.setGeometry(0,0,500,250)  # image is not going to display just now

        pixmap = QPixmap("icon.jpg")   # pixmap will be an object  and file path of the image
# still can not see the image we have to add the pixmap object to the label -

        label.setPixmap(pixmap)
# to set the size of label and size of image to fit -
        label.setScaledContents(True)
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())########forget again!

main()


