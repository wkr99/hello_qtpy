import sys  # to access command line args
from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton

# make subcl ass of  QMainWindow to containered-customize main window
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()  # must call the super for Qt object setup

        self.setWindowTitle("My App")
        button = QPushButton("Press Me!")

        self.setFixedSize(QSize(400, 300))  # fixed size, 400x300px
            # also .setMaximumSize() and .setMinimumSize()

        self.setCentralWidget(button)  # set the central widget of the Window

# one QA instance per app
# grabs command line args via sys.argv
# can pass `[]` instead of `sys.argv` if none args ever
app = QApplication(sys.argv)

window = MainWindow()  # create a Qt widget which will be our window
window.show()  # windows are hidden by default

app.exec()  # start event loop


# app won't reach here until exit (and event loop has stopped)


