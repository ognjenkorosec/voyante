from getpass import getpass

from app import app
from models import db, Zaposleni
from werkzeug.security import generate_password_hash


lozinka = getpass("Unesi zajednicku pocetnu lozinku: ")
potvrda = getpass("Potvrdi lozinku: ")

if lozinka != potvrda:
    print("Lozinke se ne poklapaju.")

elif len(lozinka) < 12:
    print("Lozinka mora imati najmanje 12 karaktera.")

else:
    with app.app_context():

        zaposleni = Zaposleni.query.filter(
            Zaposleni.email_zaposlenog.isnot(None)
        ).all()

        if not zaposleni:
            print("Nema zaposlenih sa definisanom email adresom.")

        else:
            for osoba in zaposleni:
                osoba.lozinka_hash = generate_password_hash(lozinka)

            db.session.commit()

            print(f"Lozinka je uspesno postavljena za {len(zaposleni)} zaposlenih.")