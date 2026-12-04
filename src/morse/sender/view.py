import click
import pyvisa

from morse.sender.model import model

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
def start():
    """
    Start the experiment.
    """
    m = model()
    m.start()

@cmd_group.command()
def stop():
    """
    Stop the experiment.
    """
    m = model()
    m.stop()