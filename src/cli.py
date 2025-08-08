# cli cu click pt init db si runserver
import click
from main import create_app
from db import engine, Base

@click.group()
def cli():
    """CLI pentru microserviciul math_project"""
    pass

@cli.command(name='init-db')
def init_db():
    """creaza tabelele in baza de date"""
    Base.metadata.create_all(bind=engine)
    click.echo("baza de date initializata")

@cli.command()
@click.option('--host', default='0.0.0.0', help='host pt server')
@click.option('--port', default=5000, help='port pt server')
def runserver(host, port):
    """porneste serverul Flask"""
    app = create_app()
    click.echo(f"server pe {host}:{port}")
    app.run(host=host, port=port)

if __name__ == '__main__':
    cli()
