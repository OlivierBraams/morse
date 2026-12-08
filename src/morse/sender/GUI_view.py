import sys
import pyqtgraph as pg

from PySide6 import QtWidgets
from PySide6.QtCore import Slot
import numpy as np


from morse.sender.model import model
m = model()



# PyQtGraph global options
pg.setConfigOption("background", "w")
pg.setConfigOption("foreground", "k")


# PyQtGraph global options
pg.setConfigOption("background", "w")
pg.setConfigOption("foreground", "k")

class UserInterface(QtWidgets.QMainWindow):
    """Graphical user interface for performing diode experiments,
    displaying measurement results and saving data.
    """
    def __init__(self):
        """Initialize the user interface, including the device selection,
        plot widget, measurement settings and buttons.
        """
        super().__init__()


        #centrale widget aanmaken
        central_widget = QtWidgets.QWidget()
        #centrale widget toevoegen
        self.setCentralWidget(central_widget)

        vbox = QtWidgets.QVBoxLayout()
        central_widget.setLayout(vbox)

        textedit = QtWidgets.QLineEdit()
        vbox.addWidget(textedit)


def main():
    """Initialize the Qt application, display the user interface
    and start the application event loop.
    """
    app = QtWidgets.QApplication(sys.argv)
    ui = UserInterface()
    ui.show()
    sys.exit(app.exec())



if __name__ == "__main__":
    main()
