import pyvisa

rm = pyvisa.ResourceManager("@py")

def list_resources():
    """this is the function that shows the connected devices.

    Returns:
        list: this is the list of devices that are connected.
    """
    return rm.list_resources()

print(list_resources())


class ArduinoVISADevice:
    """this is the class the arduino controller that controls and accesses the arduino.
    """
    def __init__(self,port):
        """this initializes the controller class and opens the arduino to control it.

        Args:
            port (string): this is the port that is used to open the arduino to control it.
        """
        self.device = rm.open_resource(
            port,
            read_termination="\r\n",
            write_termination="\n"
        )

    def get_identification(self):
        """this checks the identification of the arduino and returns it.

        Returns:
            string: this is the identificationof arduino.
        """
        return self.device.query("*IDN?")

    def set_output_value(self,value):
        """this sets the value that the arduino outputs into the circuit.

        Args:
            value (int): this is the value thats put out of channel 0.
        """
        self.device.query(f"OUT:CH0 {value}")

    def get_output_value(self):
        """this function checks the output value thats on channel 0.

        Returns:
            int: this is the value thats output.
        """
        return self.device.query("OUT:CH0?")

    def get_input_value(self,channel):
        """this function gets the input value on the given channel.

        Args:
            channel (int): this is number channel you want to check.

        Returns:
            int: value of the input on given channel.
        """
        return self.device.query(f"MEAS:CH{channel}?")
    

    def close_control(self):
        self.device.query("OUT:CH0 0")
        self.device.close()
