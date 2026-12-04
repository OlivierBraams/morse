from morse.receiver.model import Receiver, printDevices
import click


@click.group()
def cmd_group():
    """
    Command line interface for performing diode experiments.
    """
    pass

@cmd_group.command("list")
def list():
    printDevices()

@cmd_group.command("receive")
def get():
    receiver = Receiver('ASRL/dev/cu.usbmodem14201::INSTR')
    print(receiver.startReceive())
    
