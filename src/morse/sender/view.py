import click
import pyvisa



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