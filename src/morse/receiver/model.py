import time
from morse.receiver.controller import list_resources,ArduinoVISADevice
import threading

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
        self.device = ArduinoVISADevice(port)
        self.event = threading.Event()
        self.endsentence = False
        self.realsentence = []

    def startThread(self):
        self.thread_rec = threading.Thread(
            target=self.startReceive, daemon=True
        )
        self.thread_rec.start()
        
    def startReceive(self):
        off_time = 0
        on_time = 0

        self.device.set_output_value(1023)

        while self.running:
            if self.event.is_set():
                break
            value = int(self.device.get_input_value(self.ch))
            if value > 400 and on_time == 0:
                on_time = time.time()
                off_time = 0
            elif value <= 400 and on_time != 0:
                self.letter.append(time.time() - on_time)
                on_time = 0
                off_time = time.time()
            if (time.time() - off_time) > .7 and self.letter and on_time == 0:
                self.word.append(self.letter)
                self.letter = []
            if (time.time() - off_time) > 1 and self.word and on_time == 0:
                self.sentence.append(self.word)
                self.sentence.append([[100]])
                self.word = []
            if (time.time() - off_time) > 1.5 and self.sentence and on_time == 0 and self.endsentence is not True:
                self.sentence.append(r"\n")
                self.endsentence = True
                self.realsentence = self.sentence
                self.sentence = []

        self.device.set_output_value(0)
        return self.getSentence()
        
    def getSentence(self):
        sentence = ""
        letter = ""
        word = ""
        for i in self.realsentence:
            if i == r"\n":
                self.endsentence = False
                break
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
        self.realsentence = []
        return sentence.lower()

def printDevices():
    return list_resources()
    print(list_resources())