import sys
from PySide6.QtCore import Slot
from PySide6 import QtWidgets, QtCore
from morse.receiver.model import Receiver
import numpy as np



class UserInterface(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        centralWidget = QtWidgets.QWidget()
        self.setCentralWidget(centralWidget)

        vbox = QtWidgets.QVBoxLayout()
        centralWidget.setLayout(vbox)

        self.textEdit = QtWidgets.QTextEdit()
        vbox.addWidget(self.textEdit)

        self.receive = QtWidgets.QPushButton("Receive")
        vbox.addWidget(self.receive)

        self.stop = QtWidgets.QPushButton("Stop")
        vbox.addWidget(self.stop)

        self.receiver = Receiver('ASRL/dev/cu.usbmodem14101::INSTR')

        self.time = QtCore.QTimer()
        self.time.timeout.connect(self.printMessage)

        self.receive.clicked.connect(self.receiveStart)
        self.stop.clicked.connect(self.receiveStop)

    @Slot()
    def receiveStart(self):
        self.receiver.event.clear()
        self.receiver.startThread()
        self.time.start(100)

    @Slot()
    def receiveStop(self):
        self.time.stop()
        self.receiver.event.set()

    @Slot()
    def printMessage(self):
        sentence = self.receiver.getSentence()
        if self.receiver.endsentence:
            self.textEdit.append(sentence)

    



def main():
    app = QtWidgets.QApplication(sys.argv)
    ui = UserInterface()
    ui.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()