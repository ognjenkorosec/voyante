from flask import Flask
from config import Config
from models import db
from seed import register_seed_commands

from routes.client import client_bp
from routes.employee import employee_bp
from routes.auth import auth_bp


app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

register_seed_commands(app)

app.register_blueprint(client_bp)
app.register_blueprint(employee_bp)
app.register_blueprint(auth_bp)


@app.cli.command("init-db")
def init_db():
    db.create_all()
    print("Tabela je uspesno dodata.")
