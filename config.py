import os

class Config:
    SECRET_KEY = os.urandom(32)
    DEBUG = True

    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:@localhost/voyante_db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False