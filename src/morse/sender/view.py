import click
import pyvisa

from morse.sender.model import model
m = model()

@click.group()
def cmd_group():
    """
    Command line interface for performing diode experiments.
    """
    pass

@cmd_group.command()
def list():
    """
    return a list with all the connected ports 
    """
    rm = pyvisa.ResourceManager("@py")
    ports = rm.list_resources()

    print(ports)

@cmd_group.command()
@click.argument('message')
def message(message):
    """
    Send a message in Morse code.
    """
    m = model()
    m.main(message)
