import sys
from PySide6.QtCore import Slot
from PySide6 import QtWidgets, QtCore
from morse.receiver.model import Receiver, printDevices
import numpy as np
from morse.sender.model import model


class UserInterface(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        centralWidget = QtWidgets.QWidget()
        self.setCentralWidget(centralWidget)

        vboxmain = QtWidgets.QVBoxLayout()
        centralWidget.setLayout(vboxmain)

        self.textEdit = QtWidgets.QTextEdit()
        vboxmain.addWidget(self.textEdit)
        self.textEdit.setReadOnly(True)

        hbox = QtWidgets.QHBoxLayout()
        vboxmain.addLayout(hbox)

        vbox = QtWidgets.QVBoxLayout()
        hbox.addLayout(vbox)

        self.devices = QtWidgets.QComboBox()
        vbox.addWidget(self.devices)
        self.devices.addItems(printDevices())

        self.status_bar = QtWidgets.QStatusBar()
        self.status_bar.showMessage("Not receiving")
        vbox.addWidget(self.status_bar)

        self.receive = QtWidgets.QPushButton("Receive")
        vbox.addWidget(self.receive)

        self.stop = QtWidgets.QPushButton("Stop receiving")
        vbox.addWidget(self.stop)

        self.receiver = Receiver(self.devices.currentText())

        self.timerec = QtCore.QTimer()
        self.timerec.timeout.connect(self.recTimer)

        self.receive.clicked.connect(self.receiveStart)
        self.stop.clicked.connect(self.receiveStop)
        self.devices.currentIndexChanged.connect(self.changeIndexrec)

        vbox2 = QtWidgets.QVBoxLayout()
        hbox.addLayout(vbox2)

        self.devices2 = QtWidgets.QComboBox()
        vbox2.addWidget(self.devices2)
        self.devices2.addItems(printDevices())
        self.m = model(self.devices2.currentText())
        self.devices2.currentIndexChanged.connect(self.changeIndexsend)

        self.status_bar2 = QtWidgets.QStatusBar()
        self.status_bar2.showMessage("Not sending")
        vbox2.addWidget(self.status_bar2)

        self.timesend = QtCore.QTimer()
        self.timesend.timeout.connect(self.sendTimer)

        self.textline = QtWidgets.QLineEdit()
        vbox2.addWidget(self.textline)

        self.buttonsend = QtWidgets.QPushButton("Send")
        vbox2.addWidget(self.buttonsend)

        self.buttonsend.clicked.connect(self.send_message)

        self.clearbutton = QtWidgets.QPushButton("Clear history")
        vboxmain.addWidget(self.clearbutton)

        self.exit = QtWidgets.QPushButton("Close")
        vboxmain.addWidget(self.exit)

        self.clearbutton.clicked.connect(self.clearText)
        self.exit.clicked.connect(self.exitButton)

    @Slot()
    def exitButton(self):
        self.receiveStop()
        self.close()
    
    @Slot()
    def changeIndexrec(self):
        self.receiver = Receiver(self.devices.currentText())

    @Slot()
    def changeIndexsend(self):
        self.m = model(self.devices2.currentText())

    @Slot()
    def clearText(self):
        self.textEdit.clear()

    @Slot()
    def send_message(self):
        self.buttonsend.setEnabled(False)
        message = self.textline.text()
        self.m.startSend(message)
        self.status_bar2.showMessage("is sending")
        self.textEdit.append("(you)-- "+message)
        self.textline.clear()
        self.timesend.start(100)
    
    @Slot()
    def receiveStart(self):
        self.receive.setEnabled(False)
        self.status_bar.showMessage("is receiving")
        self.receiver.event.clear()
        self.receiver.startThread()
        self.timerec.start(100)

    @Slot()
    def receiveStop(self):
        self.status_bar.showMessage("Not receiving")
        self.receive.setEnabled(True)
        self.timerec.stop()
        self.receiver.event.set()

    @Slot()
    def sendTimer(self):
        if self.m.running == True:
            self.buttonsend.setEnabled(True)
            self.status_bar2.showMessage("Can send")
            self.m.running = False
            self.timesend.stop()

    @Slot()
    def recTimer(self):
        if self.receiver.endsentence == True:
            sentence = self.receiver.getSentence()
            self.textEdit.append("(other)-- "+sentence)

def main():
    app = QtWidgets.QApplication(sys.argv)
    ui = UserInterface()
    ui.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()