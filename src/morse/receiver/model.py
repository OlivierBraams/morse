import time
from morse.receiver.controller import list_resources,ArduinoVISADevice

print(list_resources())

#device = ArduinoVISADevice()

loop = True

while loop:
    print("ok")
    loop = False