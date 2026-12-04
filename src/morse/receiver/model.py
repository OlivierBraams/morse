import time
from morse.receiver.controller import list_resources,ArduinoVISADevice

MORSE_CODE_DICT = {
    '.-': 'A', '-...': 'B',
    '-.-.': 'C', '-..': 'D', '.': 'E',
    '..-.': 'F', '--.': 'G', '....': 'H',
    '..': 'I', '.---': 'J', '-.-': 'K',
    '.-..': 'L', '--': 'M', '-.': 'N',
    '---': 'O', '.--.': 'P', '--.-': 'Q',
    '.-.': 'R', '...': 'S', '-': 'T',
    '..-': 'U', '...-': 'V', '.--': 'W',
    '-..-': 'X', '-.--': 'Y', '--..': 'Z',
    '.----': '1', '..---': '2', '...--': '3',
    '....-': '4', '.....': '5', '-....': '6',
    '--...': '7', '---..': '8', '----.': '9',
    '-----': '0', '--..--': ',', '.-.-.-': '.',
    '..--..': '?', '-..-.': '/', '-....-': '-',
    '-.--.': '(', '-.--.-': ')', "space": " "
}

class Receiver():
    def __init__(self,port):
        self.running = True
        self.ch = 2
        self.word = []
        self.letter = []
        self.sentence = []
        self.device = ArduinoVISADevice('ASRL/dev/cu.usbmodem14201::INSTR')
        
    def startReceive(self):
        off_time = 0
        on_time = 0

        self.device.set_output_value(1023)

        while self.running:
            value = int(self.device.get_input_value(self.ch))
            if value > 500 and on_time == 0:
                on_time = time.time()
                off_time = 0
            elif value <= 500 and on_time != 0:
                self.letter.append(time.time() - on_time)
                on_time = 0
                off_time = time.time()
            if (time.time() - off_time) > .8 and self.letter and on_time == 0:
                self.word.append(self.letter)
                self.letter = []
            if (time.time() - off_time) > 1 and self.word and on_time == 0:
                self.sentence.append(self.word)
                self.sentence.append([[100]])
                self.word = []
            if (time.time() - off_time) > 2 and self.sentence and on_time == 0:
                self.running = False

        self.device.set_output_value(0)
        return self.getSentence()
        
    def getSentence(self):
        sentence = ""
        letter = ""
        word = ""
        for i in self.sentence:
            for j in i:
                for k in j:
                    if k == 100:
                        letter = "space"
                    elif k < .3:
                        letter = letter + "."
                    else:
                        letter = letter + "-"
                word += MORSE_CODE_DICT[letter]
                letter = ""
            sentence += word
            word = ""
        return sentence.lower()

def printDevices():
    print(list_resources())
