import sys  # to access command line args
from PyQt6.QtWidgets import QApplication, QWidget, QMainWindow

# one QA instance per app
# grabs command line args via sys.argv
# can pass `[]` instead of `sys.argv` if none args ever
app = QApplication(sys.argv)

window = QMainWindow()  # create a Qt widget which will be our window
window.show()  # windows are hidden by default

app.exec()  # start event loop


# app won't reach here until exit (and event loop has stopped)


