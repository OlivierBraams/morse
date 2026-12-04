import pyvisa
import click



class ArduinoVISADevice:
    """
    the class that gives the commands to the arduino, takes the output and gives an input. 
    this class is imported in the model for further calculations
    """
    def __init__(self, poort):
        """class begins with the init method, where a couple of variables are defined 

        Args:
            poort (int): asks which of the ports is connected to the arduino
        """
        rm = pyvisa.ResourceManager("@py")
        self.device = rm.open_resource(poort, read_termination="\r\n", write_termination="\n")

    def get_identification(self):
        """gives the identification of the device

        Returns:
            string: gives the information of the arduino
        """
        return self.device.query("*IDN?")

    def set_output_value(self, waarde):
        """sets an output value for the device on channel 0, also turns the input value into an integer, regardless of what the input was

        Args:
            waarde (int): the output value

        Returns:
            sets the output on channel 0
        """
        waarde = int(waarde)
        return self.device.query(f"OUT:CH0 {waarde}")


arduino = ArduinoVISADevice("ASRL/dev/cu.usbmodem101::INSTR")



