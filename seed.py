"""
SEED DATA NOTICE

All data in this file is fictional and intended exclusively
for development, testing, and demonstration purposes.

No real personal or business information is used.
JMBG values are intentionally invalid test placeholders.
"""


from datetime import date, time
from decimal import Decimal
import secrets

from models import (
    db, PrevoznikTip, Zaposleni, IzletTip, StatusRezervacije, Mesto,
    TuristickiPartner, Smestaj, SmestajnaJedinica, Prevoznik, Vodic,
    Prevoz, Izleti, AgencijskiAranzman, AranzmanJedinice, AranzmanPrevoz,
    AranzmanIzleti, Klijent, Rezervacija, KlijentRezervacija
)

def register_seed_commands(app):

    @app.cli.command("seed-prevoznik")
    def seed_prevoznik():
        tipovi = ["Autobuski", "Avio"]
        for naziv in tipovi:
            postoji = PrevoznikTip.query.filter_by(
                naziv_tipa_prevoznika=naziv
            ).first()

            if postoji is None:
                novi_tip = PrevoznikTip(naziv_tipa_prevoznika=naziv)
                db.session.add(novi_tip)

        db.session.commit()
        print("Tipovi prevoznika su uspesno dodati")

    @app.cli.command("seed-zaposleni")
    def seed_zaposleni():
        zaposleni_podaci = [
            {
                "ime_prezime_zaposlenog": "Marko Marković",
                "pol_zaposlenog": "M",
                "datum_rodjenja_zaposlenog": date(1985, 4, 12),
                "adresa_zaposlenog": "Beograd, Voždovac",
                "telefon_zaposlenog": "06011",
                "email_zaposlenog": "marko@voyante.rs"
            },
            {
                "ime_prezime_zaposlenog": "Ana Anić",
                "pol_zaposlenog": "Z",
                "datum_rodjenja_zaposlenog": date(1984, 12, 8),
                "adresa_zaposlenog": "Beograd, Palilula",
                "telefon_zaposlenog": "06012",
                "email_zaposlenog": "ana@voyante.rs"
            },
            {
                "ime_prezime_zaposlenog": "Petar Petrović",
                "pol_zaposlenog": "M",
                "datum_rodjenja_zaposlenog": date(1992, 9, 27),
                "adresa_zaposlenog": "Beograd, Savski Venac",
                "telefon_zaposlenog": "06013",
                "email_zaposlenog": "petar@voyante.rs"
            }
        ]

        for zaposlen in zaposleni_podaci:
            postoji = Zaposleni.query.filter_by(
                email_zaposlenog=zaposlen["email_zaposlenog"]
            ).first()

            if postoji is None:
                novi_zaposleni = Zaposleni(**zaposlen)
                db.session.add(novi_zaposleni)

        db.session.commit()
        print("Zaposleni su uspesno dodati")
    @app.cli.command("seed-izlet-tip")
    def seed_izlet_tip():
        tipovi = ["Kulturni", "Panoramski", "Avanturistički", "Rekreativni"]
        for naziv in tipovi:
            postoji = IzletTip.query.filter_by(
                naziv_tipa_izleta=naziv
                ).first()

            if postoji is None:
                novi_tip = IzletTip(naziv_tipa_izleta=naziv)
                db.session.add(novi_tip)

        db.session.commit()
        print("Tipovi izleta su uspesno dodati")
    @app.cli.command("seed-status")
    def seed_status():
        statusi = ["Kreirana", "Potvrđena", "Otkazana"]
        for naziv in statusi:
            postoji = StatusRezervacije.query.filter_by(
                naziv_statusa_rezervacije=naziv
                ).first()

            if postoji is None:
                novi_status = StatusRezervacije(naziv_statusa_rezervacije=naziv)
                db.session.add(novi_status)

        db.session.commit()
        print("Statusi rezervacija su uspesno dodati")
    @app.cli.command("seed-mesta")
    def seed_mesta():
        mesta = [
            {"naziv_mesta": "Beograd", "drzava_mesta": "Srbija"},
            {"naziv_mesta": "Atina", "drzava_mesta": "Grčka"},
            {"naziv_mesta": "Rim", "drzava_mesta": "Italija"},
            {"naziv_mesta": "Pariz", "drzava_mesta": "Francuska"},
            {"naziv_mesta": "Barselona", "drzava_mesta": "Španija"},
            {"naziv_mesta": "Istanbul", "drzava_mesta": "Turska"},
            {"naziv_mesta": "Beč", "drzava_mesta": "Austrija"},
            {"naziv_mesta": "Prag", "drzava_mesta": "Česka"},
            {"naziv_mesta": "Budimpešta", "drzava_mesta": "Mađarska"},
            {"naziv_mesta": "Argostoli", "drzava_mesta": "Grčka"}
        ]

        for podaci in mesta:
            postoji = Mesto.query.filter_by(
                naziv_mesta=podaci["naziv_mesta"],
                drzava_mesta=podaci["drzava_mesta"]
            ).first()

            if postoji is None:
                novo_mesto = Mesto(**podaci)
                db.session.add(novo_mesto)

        db.session.commit()
        print("Turisticka mesta su uspesno dodata.")

    @app.cli.command("seed-partneri")
    def seed_partneri():
        partneri = [
            {
                "naziv_partnera": "Hotel Aurora Roma",
                "adresa_partnera": "Via Nazionale 112, Rim",
                "telefon_partnera": "+39 1111",
                "email_partnera": "rezervacije@auroraroma.example.com",
                "vrsta_partnera": "Smeštaj",
                "zaposleni": "marko@voyante.rs"
            },
            {
                "naziv_partnera": "Hotel Vltava Praha",
                "adresa_partnera": "Nábřeží Edvarda Beneše 18, Prag",
                "telefon_partnera": "+420 1111",
                "email_partnera": "info@vltavapraha.example.com",
                "vrsta_partnera": "Smeštaj",
                "zaposleni": "ana@voyante.rs"
            },
            {
                "naziv_partnera": "Ionian Sun Resort",
                "adresa_partnera": "Lixouri Road 5, Argostoli",
                "telefon_partnera": "+30 1111",
                "email_partnera": "booking@ioniansun.example.com",
                "vrsta_partnera": "Smeštaj",
                "zaposleni": "marko@voyante.rs"
            },
            {
                "naziv_partnera": "Bosphorus View Hotel",
                "adresa_partnera": "Cumhuriyet Caddesi 44, Istanbul",
                "telefon_partnera": "+90 11111",
                "email_partnera": "reservations@bosphorusview.example.com",
                "vrsta_partnera": "Smeštaj",
                "zaposleni": "petar@voyante.rs"
            },
            {
                "naziv_partnera": "Hotel Rambla Mar",
                "adresa_partnera": "La Rambla 87, Barselona",
                "telefon_partnera": "+34 11111",
                "email_partnera": "hola@ramblamar.example.com",
                "vrsta_partnera": "Smeštaj",
                "zaposleni": "ana@voyante.rs"
            },
            
            {
                "naziv_partnera": "Balkan Expres",
                "adresa_partnera": "Bulevar Despota Stefana 15, Beograd",
                "telefon_partnera": "011 11111",
                "email_partnera": "kontakt@balkanexpres.example.com",
                "vrsta_partnera": "Prevoznik",
                "zaposleni": "petar@voyante.rs"
            },
            {
                "naziv_partnera": "Adria Sky Air",
                "adresa_partnera": "Aerodrom Nikola Tesla, Surčin",
                "telefon_partnera": "011 2222",
                "email_partnera": "charter@adriaskyair.example.com",
                "vrsta_partnera": "Prevoznik",
                "zaposleni": "petar@voyante.rs"
            },
            {
                "naziv_partnera": "Mediterano Transfers",
                "adresa_partnera": "Via del Porto 9, Rim",
                "telefon_partnera": "+39 33333",
                "email_partnera": "transfers@mediterano.example.com",
                "vrsta_partnera": "Prevoznik",
                "zaposleni": "marko@voyante.rs"
            },
            {
                "naziv_partnera": "Nikola Ilić",
                "adresa_partnera": "Beograd, Zemun",
                "telefon_partnera": "064 1333",
                "email_partnera": "nikola.ilic@example.com",
                "vrsta_partnera": "Turistički vodič",
                "zaposleni": "marko@voyante.rs"
            },
            {
                "naziv_partnera": "Jelena Savić",
                "adresa_partnera": "Novi Sad, Liman",
                "telefon_partnera": "063 999",
                "email_partnera": "jelena.savic@example.com",
                "vrsta_partnera": "Turistički vodič",
                "zaposleni": "ana@voyante.rs"
            },
            {
                "naziv_partnera": "Dimitris Papadakis",
                "adresa_partnera": "Argostoli, Kefalonija",
                "telefon_partnera": "+30 777",
                "email_partnera": "dimitris.papadakis@example.com",
                "vrsta_partnera": "Turistički vodič",
                "zaposleni": "marko@voyante.rs"
            }
        ]

        for podaci in partneri:
            postoji = TuristickiPartner.query.filter_by(
                naziv_partnera=podaci["naziv_partnera"]
            ).first()

            if postoji is None:
                zaposleni = Zaposleni.query.filter_by(
                    email_zaposlenog=podaci["zaposleni"]
                ).first()

                novi_partner = TuristickiPartner(
                    naziv_partnera=podaci["naziv_partnera"],
                    adresa_partnera=podaci["adresa_partnera"],
                    telefon_partnera=podaci["telefon_partnera"],
                    email_partnera=podaci["email_partnera"],
                    vrsta_partnera=podaci["vrsta_partnera"],
                    sifra_zaposlenog=zaposleni.sifra_zaposlenog
                )
                db.session.add(novi_partner)

        db.session.commit()
        print("Turisticki partneri su uspesno dodati")


    @app.cli.command("seed-smestaji")
    def seed_smestaji():
        smestaji = [
            {"partner": "Hotel Aurora Roma", "mesto": "Rim",
             "tip_smestaja": "Hotel", "kategorija_smestaja": "4 zvezdice"},
            {"partner": "Hotel Vltava Praha", "mesto": "Prag",
             "tip_smestaja": "Hotel", "kategorija_smestaja": "4 zvezdice"},
            {"partner": "Ionian Sun Resort", "mesto": "Argostoli",
             "tip_smestaja": "Resort", "kategorija_smestaja": "5 zvezdica"},
            {"partner": "Bosphorus View Hotel", "mesto": "Istanbul",
             "tip_smestaja": "Hotel", "kategorija_smestaja": "4 zvezdice"},
            {"partner": "Hotel Rambla Mar", "mesto": "Barselona",
             "tip_smestaja": "Hotel", "kategorija_smestaja": "3 zvezdice"}
        ]

        for podaci in smestaji:
            partner = TuristickiPartner.query.filter_by(
                naziv_partnera=podaci["partner"]
            ).first()
            mesto = Mesto.query.filter_by(
                naziv_mesta=podaci["mesto"]
            ).first()

            postoji = Smestaj.query.filter_by(
                id_partnera=partner.id_partnera,
                id_mesta=mesto.id_mesta
            ).first()

            if postoji is None:
                novi_smestaj = Smestaj(
                    id_partnera=partner.id_partnera,
                    id_mesta=mesto.id_mesta,
                    tip_smestaja=podaci["tip_smestaja"],
                    kategorija_smestaja=podaci["kategorija_smestaja"]
                )
                db.session.add(novi_smestaj)

        db.session.commit()
        print("Smestaji su uspesno dodati")

    @app.cli.command("seed-jedinice")
    def seed_jedinice():
        jedinice = [
            {"hotel": "Hotel Aurora Roma", "oznaka_jedinice": "R101", "tip_jedinice": "Dvokrevetna soba",
             "kapacitet_jedinice": 2, "opis_jedinice": "Soba sa francuskim ležajem i pogledom na unutrašnje dvorište."},
            {"hotel": "Hotel Aurora Roma", "oznaka_jedinice": "R102", "tip_jedinice": "Dvokrevetna soba",
             "kapacitet_jedinice": 2, "opis_jedinice": "Soba sa dva odvojena kreveta i radnim stolom."},
            {"hotel": "Hotel Aurora Roma", "oznaka_jedinice": "R201", "tip_jedinice": "Trokrevetna soba",
             "kapacitet_jedinice": 3, "opis_jedinice": "Prostrana soba na drugom spratu sa balkonom."},
            {"hotel": "Hotel Vltava Praha", "oznaka_jedinice": "P101", "tip_jedinice": "Dvokrevetna soba",
             "kapacitet_jedinice": 2, "opis_jedinice": "Klasična soba sa pogledom na ulicu."},
            {"hotel": "Hotel Vltava Praha", "oznaka_jedinice": "P102", "tip_jedinice": "Dvokrevetna soba",
             "kapacitet_jedinice": 2, "opis_jedinice": "Tiha soba okrenuta ka dvorištu."},
            {"hotel": "Hotel Vltava Praha", "oznaka_jedinice": "P201", "tip_jedinice": "Superior soba",
             "kapacitet_jedinice": 2, "opis_jedinice": "Soba sa pogledom na reku Vltavu."},
            {"hotel": "Ionian Sun Resort", "oznaka_jedinice": "K101", "tip_jedinice": "Dvokrevetna soba",
             "kapacitet_jedinice": 2, "opis_jedinice": "Soba sa terasom i pogledom na more."},
            {"hotel": "Ionian Sun Resort", "oznaka_jedinice": "K102", "tip_jedinice": "Dvokrevetna soba",
             "kapacitet_jedinice": 2, "opis_jedinice": "Soba u prizemlju sa direktnim izlazom u baštu."},
            {"hotel": "Ionian Sun Resort", "oznaka_jedinice": "K201", "tip_jedinice": "Porodični apartman",
             "kapacitet_jedinice": 4, "opis_jedinice": "Apartman sa dve spavaće sobe i dnevnim boravkom."},
            {"hotel": "Ionian Sun Resort", "oznaka_jedinice": "K202", "tip_jedinice": "Porodični apartman",
             "kapacitet_jedinice": 4, "opis_jedinice": "Apartman sa velikom terasom i pogledom na bazen."},
            {"hotel": "Bosphorus View Hotel", "oznaka_jedinice": "I101", "tip_jedinice": "Dvokrevetna soba",
             "kapacitet_jedinice": 2, "opis_jedinice": "Soba sa pogledom na Bosfor."},
            {"hotel": "Bosphorus View Hotel", "oznaka_jedinice": "I102", "tip_jedinice": "Dvokrevetna soba",
             "kapacitet_jedinice": 2, "opis_jedinice": "Soba sa pogledom na stari deo grada."},
            {"hotel": "Bosphorus View Hotel", "oznaka_jedinice": "I201", "tip_jedinice": "Junior suite",
             "kapacitet_jedinice": 2, "opis_jedinice": "Suite sa zasebnim dnevnim boravkom."},
            {"hotel": "Hotel Rambla Mar", "oznaka_jedinice": "B101", "tip_jedinice": "Dvokrevetna soba",
             "kapacitet_jedinice": 2, "opis_jedinice": "Svetla soba u centru grada."},
            {"hotel": "Hotel Rambla Mar", "oznaka_jedinice": "B102", "tip_jedinice": "Dvokrevetna soba",
             "kapacitet_jedinice": 2, "opis_jedinice": "Soba sa francuskim balkonom."},
            {"hotel": "Hotel Rambla Mar", "oznaka_jedinice": "B201", "tip_jedinice": "Apartman",
             "kapacitet_jedinice": 4, "opis_jedinice": "Apartman sa kuhinjom i dve spavaće sobe."}
        ]

        for podaci in jedinice:
            partner = TuristickiPartner.query.filter_by(
                naziv_partnera=podaci["hotel"]
            ).first()
            smestaj = Smestaj.query.filter_by(
                id_partnera=partner.id_partnera
            ).first()

            postoji = SmestajnaJedinica.query.filter_by(
                id_smestaja=smestaj.id_smestaja,
                oznaka_jedinice=podaci["oznaka_jedinice"]
            ).first()

            if postoji is None:
                nova_jedinica = SmestajnaJedinica(
                    id_smestaja=smestaj.id_smestaja,
                    oznaka_jedinice=podaci["oznaka_jedinice"],
                    tip_jedinice=podaci["tip_jedinice"],
                    kapacitet_jedinice=podaci["kapacitet_jedinice"],
                    opis_jedinice=podaci["opis_jedinice"]
                )
                db.session.add(nova_jedinica)

        db.session.commit()
        print("Smestajne jedinice su uspesno dodate")

    @app.cli.command("seed-prevoznici")
    def seed_prevoznici():
        prevoznici = [
            {"partner": "Balkan Expres", "tip": "Autobuski"},
            {"partner": "Adria Sky Air", "tip": "Avio"},
            {"partner": "Mediterano Transfers", "tip": "Autobuski"}
        ]

        for podaci in prevoznici:
            partner = TuristickiPartner.query.filter_by(
                naziv_partnera=podaci["partner"]
            ).first()
            tip = PrevoznikTip.query.filter_by(
                naziv_tipa_prevoznika=podaci["tip"]
            ).first()

            postoji = Prevoznik.query.filter_by(
                id_partnera=partner.id_partnera
            ).first()

            if postoji is None:
                novi_prevoznik = Prevoznik(
                    id_tipa_prevoznika=tip.id_tipa_prevoznika,
                    id_partnera=partner.id_partnera
                )
                db.session.add(novi_prevoznik)

        db.session.commit()
        print("Prevoznici su uspesno dodati")

    @app.cli.command("seed-vodici")
    def seed_vodici():
        vodici = [
            {"partner": "Nikola Ilić", "broj_licence_vodica": "RS-VOD-2018-0417"},
            {"partner": "Jelena Savić", "broj_licence_vodica": "RS-VOD-2020-0932"},
            {"partner": "Dimitris Papadakis", "broj_licence_vodica": "GR-GID-2017-5521"}
        ]

        for podaci in vodici:
            postoji = Vodic.query.filter_by(
                broj_licence_vodica=podaci["broj_licence_vodica"]
            ).first()

            if postoji is None:
                partner = TuristickiPartner.query.filter_by(
                    naziv_partnera=podaci["partner"]
                ).first()

                novi_vodic = Vodic(
                    id_partnera=partner.id_partnera,
                    broj_licence_vodica=podaci["broj_licence_vodica"]
                )
                db.session.add(novi_vodic)

        db.session.commit()
        print("Vodici su uspesno dodati")
    @app.cli.command("seed-prevoz")
    def seed_prevoz():
        prevozi = [
            {"prevoznik": "Adria Sky Air", "polazak": "Beograd", "dolazak": "Rim",
             "datum_polaska": date(2026, 12, 29), "vreme_polaska": time(7, 30),
             "datum_dolaska": date(2026, 12, 29), "vreme_dolaska": time(9, 10), "kapacitet": 150},
            {"prevoznik": "Adria Sky Air", "polazak": "Rim", "dolazak": "Beograd",
             "datum_polaska": date(2027, 1, 3), "vreme_polaska": time(18, 30),
             "datum_dolaska": date(2027, 1, 3), "vreme_dolaska": time(20, 10), "kapacitet": 150},
            {"prevoznik": "Balkan Expres", "polazak": "Beograd", "dolazak": "Prag",
             "datum_polaska": date(2026, 12, 28), "vreme_polaska": time(18, 0),
             "datum_dolaska": date(2026, 12, 29), "vreme_dolaska": time(7, 30), "kapacitet": 50},
            {"prevoznik": "Balkan Expres", "polazak": "Prag", "dolazak": "Beograd",
             "datum_polaska": date(2027, 1, 2), "vreme_polaska": time(17, 0),
             "datum_dolaska": date(2027, 1, 3), "vreme_dolaska": time(6, 30), "kapacitet": 50},

            {"prevoznik": "Adria Sky Air", "polazak": "Beograd", "dolazak": "Argostoli",
             "datum_polaska": date(2027, 7, 10), "vreme_polaska": time(6, 40),
             "datum_dolaska": date(2027, 7, 10), "vreme_dolaska": time(8, 30), "kapacitet": 180},
            {"prevoznik": "Adria Sky Air", "polazak": "Argostoli", "dolazak": "Beograd",
             "datum_polaska": date(2027, 7, 20), "vreme_polaska": time(20, 30),
             "datum_dolaska": date(2027, 7, 20), "vreme_dolaska": time(22, 20), "kapacitet": 180},
            {"prevoznik": "Adria Sky Air", "polazak": "Beograd", "dolazak": "Istanbul",
             "datum_polaska": date(2026, 11, 5), "vreme_polaska": time(9, 0),
             "datum_dolaska": date(2026, 11, 5), "vreme_dolaska": time(12, 50), "kapacitet": 120},
            {"prevoznik": "Adria Sky Air", "polazak": "Istanbul", "dolazak": "Beograd",
             "datum_polaska": date(2026, 11, 8), "vreme_polaska": time(20, 0),
             "datum_dolaska": date(2026, 11, 8), "vreme_dolaska": time(21, 35), "kapacitet": 120},
        
            {"prevoznik": "Adria Sky Air", "polazak": "Beograd", "dolazak": "Barselona",
             "datum_polaska": date(2027, 5, 6), "vreme_polaska": time(6, 30),
             "datum_dolaska": date(2027, 5, 6), "vreme_dolaska": time(8, 50), "kapacitet": 150},
            {"prevoznik": "Adria Sky Air", "polazak": "Barselona", "dolazak": "Beograd",
             "datum_polaska": date(2027, 5, 11), "vreme_polaska": time(21, 0),
             "datum_dolaska": date(2027, 5, 11), "vreme_dolaska": time(23, 20), "kapacitet": 150},
            {"prevoznik": "Mediterano Transfers", "polazak": "Rim", "dolazak": "Rim",
             "datum_polaska": date(2026, 12, 30), "vreme_polaska": time(8, 30),
             "datum_dolaska": date(2026, 12, 30), "vreme_dolaska": time(9, 0), "kapacitet": 50},
            {"prevoznik": "Mediterano Transfers", "polazak": "Prag", "dolazak": "Prag",
             "datum_polaska": date(2026, 12, 30), "vreme_polaska": time(9, 30),
             "datum_dolaska": date(2026, 12, 30), "vreme_dolaska": time(10, 0), "kapacitet": 50},
            {"prevoznik": "Mediterano Transfers", "polazak": "Argostoli", "dolazak": "Argostoli",
             "datum_polaska": date(2027, 7, 13), "vreme_polaska": time(9, 0),
             "datum_dolaska": date(2027, 7, 13), "vreme_dolaska": time(9, 30), "kapacitet": 50},
            {"prevoznik": "Mediterano Transfers", "polazak": "Argostoli", "dolazak": "Argostoli",
             "datum_polaska": date(2027, 7, 15), "vreme_polaska": time(9, 30),
             "datum_dolaska": date(2027, 7, 15), "vreme_dolaska": time(10, 0), "kapacitet": 50},
            {"prevoznik": "Mediterano Transfers", "polazak": "Argostoli", "dolazak": "Argostoli",
             "datum_polaska": date(2027, 7, 17), "vreme_polaska": time(7, 30),
             "datum_dolaska": date(2027, 7, 17), "vreme_dolaska": time(8, 0), "kapacitet": 50},
            {"prevoznik": "Mediterano Transfers", "polazak": "Istanbul", "dolazak": "Istanbul",
             "datum_polaska": date(2026, 11, 6), "vreme_polaska": time(13, 30),
             "datum_dolaska": date(2026, 11, 6), "vreme_dolaska": time(14, 0), "kapacitet": 50},
            {"prevoznik": "Mediterano Transfers", "polazak": "Barselona", "dolazak": "Barselona",
             "datum_polaska": date(2027, 5, 8), "vreme_polaska": time(9, 30),
             "datum_dolaska": date(2027, 5, 8), "vreme_dolaska": time(10, 0), "kapacitet": 50}
        ]

        for podaci in prevozi:
            partner = TuristickiPartner.query.filter_by(
                naziv_partnera=podaci["prevoznik"]
            ).first()
            prevoznik = Prevoznik.query.filter_by(
                id_partnera=partner.id_partnera
            ).first()
            mesto_polaska = Mesto.query.filter_by(
                naziv_mesta=podaci["polazak"]
            ).first()
            mesto_dolaska = Mesto.query.filter_by(
                naziv_mesta=podaci["dolazak"]
            ).first()

            postoji = Prevoz.query.filter_by(
                id_prevoznika=prevoznik.id_prevoznika,
                id_mesta_polaska=mesto_polaska.id_mesta,
                id_mesta_dolaska=mesto_dolaska.id_mesta,
                datum_polaska_prevoza=podaci["datum_polaska"]
            ).first()

            if postoji is None:
                novi_prevoz = Prevoz(
                    id_prevoznika=prevoznik.id_prevoznika,
                    id_mesta_polaska=mesto_polaska.id_mesta,
                    id_mesta_dolaska=mesto_dolaska.id_mesta,
                    datum_polaska_prevoza=podaci["datum_polaska"],
                    vreme_polaska_prevoza=podaci["vreme_polaska"],
                    datum_dolaska_prevoza=podaci["datum_dolaska"],
                    vreme_dolaska_prevoza=podaci["vreme_dolaska"],
                    kapacitet_prevoza=podaci["kapacitet"]
                )
                db.session.add(novi_prevoz)

        db.session.commit()
        print("Prevozi su uspesno dodati")

    @app.cli.command("seed-izleti")
    def seed_izleti():
        izleti = [
            {
                "naziv_izleta": "Koloseum i Rimski forum",
                "opis_izleta": "Obilazak čuvenog Koloseuma, nekadašnjeg centra gladijatorskih borbi, i Rimskog foruma, političkog i društvenog središta antičkog Rima.",
                "datum_izleta": date(2026, 12, 30), "vreme_polaska": time(9, 0), "maksimum": 25,
                "mesto": "Rim", "tip": "Kulturni", "vodic": "Nikola Ilić", "zaposleni": "marko@voyante.rs"
},
            {
                "naziv_izleta": "Pražki zamak i Stari grad",
                "opis_izleta": "Obilazak Pražkog zamka, katedrale Svetog Vita, Karlovog mosta i Starogradskog trga sa astronomskim satom.",
                "datum_izleta": date(2026, 12, 30), "vreme_polaska": time(10, 0), "maksimum": 30,
                "mesto": "Prag", "tip": "Kulturni", "vodic": "Jelena Savić", "zaposleni": "ana@voyante.rs"
            },
            {
                "naziv_izleta": "Plaža Mirtos",
                "opis_izleta": "Celodnevno kupanje na jednoj od najlepših plaža Jonskog mora, uz slobodno vreme i zaustavljanje na vidikovcu iznad zaliva.",
                "datum_izleta": date(2027, 7, 13), "vreme_polaska": time(9, 30), "maksimum": 40,
                "mesto": "Argostoli", "tip": "Rekreativni", "vodic": "Dimitris Papadakis", "zaposleni": "marko@voyante.rs"
            },
            {
                "naziv_izleta": "Jezero Melisani i pećina Drogarati",
                "opis_izleta": "Plovidba čamcem po podzemnom jezeru Melisani i obilazak pećine Drogarati sa impresivnim stalaktitima.",
                "datum_izleta": date(2027, 7, 15), "vreme_polaska": time(10, 0), "maksimum": 30,
                "mesto": "Argostoli", "tip": "Panoramski", "vodic": "Dimitris Papadakis", "zaposleni": "marko@voyante.rs"
            },
            {
                "naziv_izleta": "Planinarenje na Ainos",
                "opis_izleta": "Lagano planinarenje stazom kroz šumu kefalonijske jele do vrha planine Ainos sa pogledom na sva Jonska ostrva.",
                "datum_izleta": date(2027, 7, 17), "vreme_polaska": time(8, 0), "maksimum": 15,
                "mesto": "Argostoli", "tip": "Avanturistički", "vodic": "Dimitris Papadakis", "zaposleni": "marko@voyante.rs"
            },
            {
                "naziv_izleta": "Krstarenje Bosforom",
                "opis_izleta": "Krstarenje brodom između evropske i azijske obale sa pogledom na palate, tvrđave i mostove Istanbula.",
                "datum_izleta": date(2026, 11, 6), "vreme_polaska": time(14, 0), "maksimum": 40,
                "mesto": "Istanbul", "tip": "Panoramski", "vodic": "Jelena Savić", "zaposleni": "petar@voyante.rs"
            },
            {
                "naziv_izleta": "Sagrada Familija i Park Gvelj",
                "opis_izleta": "Obilazak Gaudijevih remek-dela: bazilike Sagrada Familija i parka Gvelj sa čuvenom mozaičnom terasom.",
                "datum_izleta": date(2027, 5, 8), "vreme_polaska": time(10, 0), "maksimum": 25,
                "mesto": "Barselona", "tip": "Kulturni", "vodic": "Nikola Ilić", "zaposleni": "ana@voyante.rs"
            }
        ]

        for podaci in izleti:
            postoji = Izleti.query.filter_by(
                naziv_izleta=podaci["naziv_izleta"]
            ).first()

            if postoji is None:
                mesto = Mesto.query.filter_by(
                    naziv_mesta=podaci["mesto"]
                ).first()
                tip = IzletTip.query.filter_by(
                    naziv_tipa_izleta=podaci["tip"]
                ).first()
                partner_vodic = TuristickiPartner.query.filter_by(
                    naziv_partnera=podaci["vodic"]
                ).first()
                vodic = Vodic.query.filter_by(
                    id_partnera=partner_vodic.id_partnera
                ).first()
                zaposleni = Zaposleni.query.filter_by(
                    email_zaposlenog=podaci["zaposleni"]
                ).first()
                prevoz = Prevoz.query.filter_by(
                    id_mesta_polaska=mesto.id_mesta,
                    id_mesta_dolaska=mesto.id_mesta,
                    datum_polaska_prevoza=podaci["datum_izleta"]
                ).first()

                novi_izlet = Izleti(
                    naziv_izleta=podaci["naziv_izleta"],
                    opis_izleta=podaci["opis_izleta"],
                    datum_izleta=podaci["datum_izleta"],
                    vreme_polaska_izleta=podaci["vreme_polaska"],
                    maksimalan_broj_ucesnika_izleta=podaci["maksimum"],
                    id_mesta=mesto.id_mesta,
                    id_tipa_izleta=tip.id_tipa_izleta,
                    id_vodica=vodic.id_vodica,
                    id_prevoza=prevoz.id_prevoza,
                    sifra_zaposlenog=zaposleni.sifra_zaposlenog
                )
                db.session.add(novi_izlet)

        db.session.commit()
        print("Izleti su uspesno dodati")

    @app.cli.command("seed-aranzmani")
    def seed_aranzmani():
        aranzmani = [
            {
                "naziv_aranzmana": "Doček Nove godine u Rimu",
                "opis_aranzmana": "Pet noćenja u centru Rima, let iz Beograda, obilazak Koloseuma i Rimskog foruma i svečana večera u hotelu za doček Nove godine.",
                "hotel": "Hotel Aurora Roma", "cena": Decimal("689.00"),
                "pocetak_prodaje": date(2026, 9, 1), "kraj_prodaje": date(2026, 12, 20),
                "polazak": date(2026, 12, 29), "povratak": date(2027, 1, 3),
                "zaposleni": "marko@voyante.rs"
            },
            {
                "naziv_aranzmana": "Doček Nove godine u Pragu",
                "opis_aranzmana": "Šest noćenja u Pragu, autobuski prevoz iz Beograda i obilazak Pražkog zamka i Starog grada. Doček uz vatromet na Karlovom mostu.",
                "hotel": "Hotel Vltava Praha", "cena": Decimal("429.00"),
                "pocetak_prodaje": date(2026, 9, 15), "kraj_prodaje": date(2026, 12, 22),
                "polazak": date(2026, 12, 28), "povratak": date(2027, 1, 3),
                "zaposleni": "ana@voyante.rs"
            },
            {
                "naziv_aranzmana": "Letovanje na Kefaloniji 2027",
                "opis_aranzmana": "Deset noćenja u resortu na Jonskom moru, let iz Beograda i tri izleta: plaža Mirtos, jezero Melisani sa pećinom Drogarati i planinarenje na Ainos.",
                "hotel": "Ionian Sun Resort", "cena": Decimal("899.00"),
                "pocetak_prodaje": date(2026, 11, 1), "kraj_prodaje": date(2027, 5, 31),
                "polazak": date(2027, 7, 10), "povratak": date(2027, 7, 20),
                "zaposleni": "marko@voyante.rs"
            },
            {
                "naziv_aranzmana": "Istanbul - jesenji vikend",
                "opis_aranzmana": "Tri noćenja u Istanbulu sa pogledom na Bosfor, let iz Beograda i krstarenje Bosforom.",
                "hotel": "Bosphorus View Hotel", "cena": Decimal("329.00"),
                "pocetak_prodaje": date(2026, 8, 1), "kraj_prodaje": date(2026, 10, 15),
                "polazak": date(2026, 11, 5), "povratak": date(2026, 11, 8),
                "zaposleni": "petar@voyante.rs"
            },
            {
                "naziv_aranzmana": "Barselona - prolećno putovanje",
                "opis_aranzmana": "Pet noćenja u centru Barselone, let iz Beograda i obilazak Gaudijevih remek-dela: Sagrada Familija i Park Gvelj.",
                "hotel": "Hotel Rambla Mar", "cena": Decimal("579.00"),
                "pocetak_prodaje": date(2027, 1, 15), "kraj_prodaje": date(2027, 4, 1),
                "polazak": date(2027, 5, 6), "povratak": date(2027, 5, 11),
                "zaposleni": "ana@voyante.rs"
            }
        ]

        for podaci in aranzmani:
            postoji = AgencijskiAranzman.query.filter_by(
                naziv_aranzmana=podaci["naziv_aranzmana"]
            ).first()

            if postoji is None:
                partner = TuristickiPartner.query.filter_by(
                    naziv_partnera=podaci["hotel"]
                ).first()
                smestaj = Smestaj.query.filter_by(
                    id_partnera=partner.id_partnera
                ).first()
                zaposleni = Zaposleni.query.filter_by(
                    email_zaposlenog=podaci["zaposleni"]
                ).first()

                novi_aranzman = AgencijskiAranzman(
                    naziv_aranzmana=podaci["naziv_aranzmana"],
                    opis_aranzmana=podaci["opis_aranzmana"],
                    id_smestaja=smestaj.id_smestaja,
                    cena_aranzmana=podaci["cena"],
                    datum_pocetka_prodaje_aranzmana=podaci["pocetak_prodaje"],
                    datum_zavrsetka_prodaje_aranzmana=podaci["kraj_prodaje"],
                    datum_polaska_aranzmana=podaci["polazak"],
                    datum_povratka_aranzmana=podaci["povratak"],
                    sifra_zaposlenog=zaposleni.sifra_zaposlenog
                )
                db.session.add(novi_aranzman)

        db.session.commit()
        print("Aranzmani su uspesno dodati")

    @app.cli.command("seed-aranzman-jedinice")
    def seed_aranzman_jedinice():
        aranzmani = AgencijskiAranzman.query.all()

        for aranzman in aranzmani:
            jedinice = SmestajnaJedinica.query.filter_by(
                id_smestaja=aranzman.id_smestaja
            ).all()

            for jedinica in jedinice:
                postoji = AranzmanJedinice.query.filter_by(
                    id_aranzmana=aranzman.id_aranzmana,
                    id_jedinice=jedinica.id_jedinice
                ).first()

                if postoji is None:
                    nova_veza = AranzmanJedinice(
                        id_aranzmana=aranzman.id_aranzmana,
                        id_jedinice=jedinica.id_jedinice
                    )
                    db.session.add(nova_veza)

        db.session.commit()
        print("Jedinice aranzmana su uspesno dodate")

    @app.cli.command("seed-aranzman-prevoz")
    def seed_aranzman_prevoz():
        veze = [
            {"aranzman": "Doček Nove godine u Rimu", "polazak": "Beograd", "dolazak": "Rim", "datum": date(2026, 12, 29)},
            {"aranzman": "Doček Nove godine u Rimu", "polazak": "Rim", "dolazak": "Beograd", "datum": date(2027, 1, 3)},
            {"aranzman": "Doček Nove godine u Pragu", "polazak": "Beograd", "dolazak": "Prag", "datum": date(2026, 12, 28)},
            {"aranzman": "Doček Nove godine u Pragu", "polazak": "Prag", "dolazak": "Beograd", "datum": date(2027, 1, 2)},
            {"aranzman": "Letovanje na Kefaloniji 2027", "polazak": "Beograd", "dolazak": "Argostoli", "datum": date(2027, 7, 10)},
            {"aranzman": "Letovanje na Kefaloniji 2027", "polazak": "Argostoli", "dolazak": "Beograd", "datum": date(2027, 7, 20)},
            {"aranzman": "Istanbul - jesenji vikend", "polazak": "Beograd", "dolazak": "Istanbul", "datum": date(2026, 11, 5)},
            {"aranzman": "Istanbul - jesenji vikend", "polazak": "Istanbul", "dolazak": "Beograd", "datum": date(2026, 11, 8)},
            {"aranzman": "Barselona - prolećno putovanje", "polazak": "Beograd", "dolazak": "Barselona", "datum": date(2027, 5, 6)},
            {"aranzman": "Barselona - prolećno putovanje", "polazak": "Barselona", "dolazak": "Beograd", "datum": date(2027, 5, 11)}
        ]

        for podaci in veze:
            aranzman = AgencijskiAranzman.query.filter_by(
                naziv_aranzmana=podaci["aranzman"]
            ).first()
            mesto_polaska = Mesto.query.filter_by(
                naziv_mesta=podaci["polazak"]
            ).first()
            mesto_dolaska = Mesto.query.filter_by(
                naziv_mesta=podaci["dolazak"]
            ).first()
            prevoz = Prevoz.query.filter_by(
                id_mesta_polaska=mesto_polaska.id_mesta,
                id_mesta_dolaska=mesto_dolaska.id_mesta,
                datum_polaska_prevoza=podaci["datum"]
            ).first()

            postoji = AranzmanPrevoz.query.filter_by(
                id_aranzmana=aranzman.id_aranzmana,
                id_prevoza=prevoz.id_prevoza
            ).first()

            if postoji is None:
                nova_veza = AranzmanPrevoz(
                    id_aranzmana=aranzman.id_aranzmana,
                    id_prevoza=prevoz.id_prevoza
                )
                db.session.add(nova_veza)

        db.session.commit()
        print("Prevozi aranzmana su uspesno dodati")

    @app.cli.command("seed-aranzman-izleti")
    def seed_aranzman_izleti():
        veze = [
            {"aranzman": "Doček Nove godine u Rimu", "izlet": "Koloseum i Rimski forum"},
            {"aranzman": "Doček Nove godine u Pragu", "izlet": "Pražki zamak i Stari grad"},
            {"aranzman": "Letovanje na Kefaloniji 2027", "izlet": "Plaža Mirtos"},
            {"aranzman": "Letovanje na Kefaloniji 2027", "izlet": "Jezero Melisani i pećina Drogarati"},
            {"aranzman": "Letovanje na Kefaloniji 2027", "izlet": "Planinarenje na Ainos"},
            {"aranzman": "Istanbul - jesenji vikend", "izlet": "Krstarenje Bosforom"},
            {"aranzman": "Barselona - prolećno putovanje", "izlet": "Sagrada Familija i Park Gvelj"}
        ]

        for podaci in veze:
            aranzman = AgencijskiAranzman.query.filter_by(
                naziv_aranzmana=podaci["aranzman"]
            ).first()
            izlet = Izleti.query.filter_by(
                naziv_izleta=podaci["izlet"]
            ).first()

            postoji = AranzmanIzleti.query.filter_by(
                id_aranzmana=aranzman.id_aranzmana,
                id_izleta=izlet.id_izleta
            ).first()

            if postoji is None:
                nova_veza = AranzmanIzleti(
                    id_aranzmana=aranzman.id_aranzmana,
                    id_izleta=izlet.id_izleta
                )
                db.session.add(nova_veza)

        db.session.commit()
        print("Izleti aranzmana su uspesno dodati")

    @app.cli.command("seed-klijenti")
    def seed_klijenti():
        klijenti = [
            {
                "jmbg": "1111111111111",
                "ime_prezime_klijenta": "Milica Jovanovic",
                "pol_klijenta": "Z",
                "adresa_klijenta": "Beograd, Zvezdara",
                "datum_rodjenja_klijenta": date(1990, 3, 15),
                "email_klijenta": "milica.jovanovic@example.com",
                "telefon_klijenta": "064 100 2001"
            },
            {
                "jmbg": "1111111111112",
                "ime_prezime_klijenta": "Nikola Stojanović",
                "pol_klijenta": "M",
                "adresa_klijenta": "Beograd, Zvezdara",
                "datum_rodjenja_klijenta": date(1987, 11, 2),
                "email_klijenta": "nikola.stojanovic@example.com",
                "telefon_klijenta": "064 100 2002"
            },
            {
                "jmbg": "1111111111113",
                "ime_prezime_klijenta": "Jovana Ilić",
                "pol_klijenta": "Z",
                "adresa_klijenta": "Novi Sad, Detelinara",
                "datum_rodjenja_klijenta": date(1995, 7, 21),
                "email_klijenta": "jovana.ilic@example.com",
                "telefon_klijenta": "063 100 2003"
            },
            {
                "jmbg": "1111111111114",
                "ime_prezime_klijenta": "Stefan Đorđević",
                "pol_klijenta": "M",
                "adresa_klijenta": "Niš, Medijana",
                "datum_rodjenja_klijenta": date(1982, 1, 30),
                "email_klijenta": "stefan.djordjevic@example.com",
                "telefon_klijenta": "065 100 2004"
            },
            {
                "jmbg": "1111111111115",
                "ime_prezime_klijenta": "Marija Nikolić",
                "pol_klijenta": "Z",
                "adresa_klijenta": "Niš, Medijana",
                "datum_rodjenja_klijenta": date(1978, 9, 9),
                "email_klijenta": "marija.nikolic@example.com",
                "telefon_klijenta": "065 100 2005"
            },
            {
                "jmbg": "1111111111116",
                "ime_prezime_klijenta": "Luka Petrović",
                "pol_klijenta": "M",
                "adresa_klijenta": "Kragujevac, Aerodrom",
                "datum_rodjenja_klijenta": date(2001, 5, 18),
                "email_klijenta": "luka.petrovic@example.com",
                "telefon_klijenta": "066 100 2006"
            },
            {
                "jmbg": "1111111111117",
                "ime_prezime_klijenta": "Ivana Kovačević",
                "pol_klijenta": "Z",
                "adresa_klijenta": "Beograd, Vračar",
                "datum_rodjenja_klijenta": date(1993, 12, 4),
                "email_klijenta": "ivana.kovacevic@example.com",
                "telefon_klijenta": "064 100 2007"
            }
        ]

        for podaci in klijenti:
            postoji = Klijent.query.filter_by(
                jmbg=podaci["jmbg"]
            ).first()

            if postoji is None:
                novi_klijent = Klijent(**podaci)
                db.session.add(novi_klijent)

        db.session.commit()
        print("Klijenti su uspesno dodati")


    @app.cli.command("seed-rezervacije")
    def seed_rezervacije():
        rezervacije = [
            {
                "aranzman": "Doček Nove godine u Rimu", "status": "Potvrđena",
                "datum_rezervacije": date(2026, 10, 12), "zaposleni": "marko@voyante.rs",
                "nosilac": "milica.jovanovic@example.com",
                "putnici": ["milica.jovanovic@example.com", "nikola.stojanovic@example.com"]
            },
            {
                "aranzman": "Doček Nove godine u Rimu", "status": "Kreirana",
                "datum_rezervacije": date(2026, 11, 20), "zaposleni": None,
                "nosilac": "jovana.ilic@example.com",
                "putnici": ["jovana.ilic@example.com"]
            },
            {
                "aranzman": "Letovanje na Kefaloniji 2027", "status": "Potvrđena",
                "datum_rezervacije": date(2026, 11, 25), "zaposleni": "marko@voyante.rs",
                "nosilac": "stefan.djordjevic@example.com",
                "putnici": ["stefan.djordjevic@example.com", "marija.nikolic@example.com", "luka.petrovic@example.com"]
            },
            {
                "aranzman": "Istanbul - jesenji vikend", "status": "Otkazana",
                "datum_rezervacije": date(2026, 9, 10), "zaposleni": "ana@voyante.rs",
                "nosilac": "marija.nikolic@example.com",
                "putnici": ["marija.nikolic@example.com"],
                "iznos_obestecenja": Decimal("50.00"),
                "osnov_otkaza": "Zdravstveni razlozi klijenta",
                "datum_otkaza": date(2026, 10, 20)
            },
            {
                "aranzman": "Doček Nove godine u Pragu", "status": "Potvrđena",
                "datum_rezervacije": date(2026, 10, 30), "zaposleni": "ana@voyante.rs",
                "nosilac": "ivana.kovacevic@example.com",
                "putnici": ["ivana.kovacevic@example.com", "luka.petrovic@example.com"]
            }
        ]

        for podaci in rezervacije:
            aranzman = AgencijskiAranzman.query.filter_by(
                naziv_aranzmana=podaci["aranzman"]
            ).first()
            nosilac = Klijent.query.filter_by(
                email_klijenta=podaci["nosilac"]
            ).first()

            postoji = Rezervacija.query.join(KlijentRezervacija).filter(
                Rezervacija.id_aranzmana == aranzman.id_aranzmana,
                KlijentRezervacija.jmbg == nosilac.jmbg,
                KlijentRezervacija.nosilac_rezervacije == True
            ).first()

            if postoji is None:
                status = StatusRezervacije.query.filter_by(
                    naziv_statusa_rezervacije=podaci["status"]
                ).first()

                sifra = None
                if podaci["zaposleni"] is not None:
                    zaposleni = Zaposleni.query.filter_by(
                        email_zaposlenog=podaci["zaposleni"]
                    ).first()
                    sifra = zaposleni.sifra_zaposlenog

                putnici = []
                for email in podaci["putnici"]:
                    klijent = Klijent.query.filter_by(
                        email_klijenta=email
                    ).first()
                    putnici.append(KlijentRezervacija(
                        jmbg=klijent.jmbg,
                        nosilac_rezervacije=(email == podaci["nosilac"])
                    ))

                token = secrets.token_urlsafe(16)

                nova_rezervacija = Rezervacija(
                    pristupni_token=token,
                    datum_rezervacije=podaci["datum_rezervacije"],
                    id_statusa_rezervacije=status.id_statusa_rezervacije,
                    id_aranzmana=aranzman.id_aranzmana,
                    sifra_zaposlenog=sifra,
                    iznos_obestecenja_rezervacije=podaci.get("iznos_obestecenja"),
                    osnov_otkaza_rezervacije=podaci.get("osnov_otkaza"),
                    datum_otkaza_rezervacije=podaci.get("datum_otkaza"),
                    putnici=putnici
                )
                db.session.add(nova_rezervacija)
                print("Token za", podaci["nosilac"], ":", token)

        db.session.commit()
        print("Rezervacije su uspesno dodate")