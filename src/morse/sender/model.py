import numpy as np
import time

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
        self.arduino = ArduinoVISADevice("ASRL/dev/cu.usbmodem14201::INSTR")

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
                    '0':'-----', ',':'--..--', '.':'.-.-.-',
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


    def send_message(self, message):
        confirm = input(f"Are you sure you want to send the message '{message}'? (y/n): ")
        if confirm.lower() == 'y':
            print("Working on it!")
            morse_message = self.encrypt(message.upper())
            for symbol in morse_message:
                if symbol == '.':
                    self.arduino.set_output_value(1023)  # Turn on for dot
                    time.sleep(0.2)  # Duration of dot
                    self.arduino.set_output_value(0)  # Turn off
                    time.sleep(0.2)  # Space between symbols
                elif symbol == '-':
                    self.arduino.set_output_value(1023)  # Turn on for dash
                    time.sleep(0.6)  # Duration of dash
                    self.arduino.set_output_value(0)  # Turn off
                    time.sleep(0.2)  # Space between symbols
                elif symbol == ' ':
                    time.sleep(0.6)  # Space between letters
            print("Message sent!")

    def send_message_GUI(self, message):        
        morse_message = self.encrypt(message.upper())
        for symbol in morse_message:
            if symbol == '.':
                self.arduino.set_output_value(1023)  # Turn on for dot
                time.sleep(0.2)  # Duration of dot
                self.arduino.set_output_value(0)  # Turn off
                time.sleep(0.2)  # Space between symbols
            elif symbol == '-':
                self.arduino.set_output_value(1023)  # Turn on for dash
                time.sleep(0.6)  # Duration of dash
                self.arduino.set_output_value(0)  # Turn off
                time.sleep(0.2)  # Space between symbols
            elif symbol == ' ':
                time.sleep(0.6)  # Space between letters
     
            

    def main(self, message):
            result = self.encrypt(message.upper())
            print (f"Encrypted message for {message}: {result}")
            self.send_message(message)
    

arduino = ArduinoVISADevice("ASRL/dev/cu.usbmodem101::INSTR")
arduino.set_output_value(0)
