class Config:
    SECRET_KEY = "neka-lozinka"
    DEBUG = True

    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:@localhost/voyante_db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False