
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")

    if not SECRET_KEY:
        raise RuntimeError("SECRET_KEY nije definisan. Dodajte ga u .env fajl.")


    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:@localhost/voyante_db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
