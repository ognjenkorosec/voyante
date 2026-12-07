
from flask import Flask
from config import Config
from models import db
from seed import register_seed_commands


app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

register_seed_commands(app)


@app.cli.command("init-db")
def init_db():
    db.create_all()
    print("Tabela je uspesno dodata.")


@app.route("/")
def pocetna():
    return 'Dobrodosli u Voyante'
