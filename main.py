import click
from rich.console import Console

console = Console()

# testing pipes hub merge pr

@click.group()
def cli():
    """FileKeeper - Advanced CLI File Organizer & Metadata Tracker"""
    pass

@cli.command()
def hello():
    """Test command to verify setup"""
    console.print("🚀 FileKeeper is working!", style="bold green")

if __name__ == "__main__":
    cli()
