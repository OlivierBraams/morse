import numpy as np

from morse.sender.controller import ArduinoVISADevice




class model:
    """
    the class that gives the commands to the arduino, takes the output and gives an input. 
    this class is imported in the model for further calculations
    """
    def __init__(self):
        """class begins with the init method, where a couple of variables are defined 

        Args:
            poort (int): asks which of the ports is connected to the arduino
        """
        self.arduino = ArduinoVISADevice("ASRL/dev/cu.usbmodem101::INSTR")

        self.MORSE_CODE_DICT = { 'A':'.-', 'B':'-...',
                    'C':'-.-.', 'D':'-..', 'E':'.',
                    'F':'..-.', 'G':'--.', 'H':'....',
                    'I':'..', 'J':'.---', 'K':'-.-',
                    'L':'.-..', 'M':'--', 'N':'-.',
                    'O':'---', 'P':'.--.', 'Q':'--.-',
                    'R':'.-.', 'S':'...', 'T':'-',
                    'U':'..-', 'V':'...-', 'W':'.--',
                    'X':'-..-', 'Y':'-.--', 'Z':'--..',
                    '1':'.----', '2':'..---', '3':'...--',
                    '4':'....-', '5':'.....', '6':'-....',
                    '7':'--...', '8':'---..', '9':'----.',
                    '0':'-----', ', ':'--..--', '.':'.-.-.-',
                    '?':'..--..', '/':'-..-.', '-':'-....-',
                    '(':'-.--.', ')':'-.--.-'}

    def encrypt(self, message):
        cipher = ''
        for letter in message:
            if letter != ' ':

                # Looks up the dictionary and adds the
                # corresponding morse code
                # along with a space to separate
                # morse codes for different characters
                cipher += self.MORSE_CODE_DICT[letter] + ' '
            else:
                # 1 space indicates different characters
                # and 2 indicates different words
                cipher += ' '

        return cipher

    def message(self):
        self.message = input("Enter the message you want to send: ")
        return self.message


    def main(self, message):
        result = self.encrypt(message.upper())
        print (result)
        


