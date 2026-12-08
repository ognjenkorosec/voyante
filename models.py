from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


# ======================================================================
# GRUPA 1: tabele bez stranih ključeva
# ======================================================================

class Mesto(db.Model):
    __tablename__ = "mesto"

    id_mesta = db.Column(db.Integer, primary_key=True)
    naziv_mesta = db.Column(db.String(100), nullable=False)
    drzava_mesta = db.Column(db.String(100), nullable=False)


class Zaposleni(db.Model):
    __tablename__ = "zaposleni"

    sifra_zaposlenog = db.Column(db.Integer, primary_key=True)
    ime_prezime_zaposlenog = db.Column(db.String(120), nullable=False)
    pol_zaposlenog = db.Column(db.String(1), nullable=True)
    datum_rodjenja_zaposlenog = db.Column(db.Date, nullable=True)
    adresa_zaposlenog = db.Column(db.String(200), nullable=True)
    telefon_zaposlenog = db.Column(db.String(30), nullable=True)
    email_zaposlenog = db.Column(db.String(120), nullable=True)
    lozinka_hash = db.Column(db.String(255), nullable=True)


class TuristickiPartner(db.Model):
    __tablename__ = "turisticki_partner"

    id_partnera = db.Column(db.Integer, primary_key=True)
    naziv_partnera = db.Column(db.String(150), nullable=False)
    adresa_partnera = db.Column(db.String(200), nullable=True)
    telefon_partnera = db.Column(db.String(30), nullable=True)
    email_partnera = db.Column(db.String(120), nullable=True)
    vrsta_partnera = db.Column(db.String(50), nullable=True)
    sifra_zaposlenog = db.Column(db.Integer, db.ForeignKey("zaposleni.sifra_zaposlenog"), nullable=False)

    zaposleni = db.relationship("Zaposleni")


class PrevoznikTip(db.Model):
    __tablename__ = "prevoznik_tip"

    id_tipa_prevoznika = db.Column(db.Integer, primary_key=True)
    naziv_tipa_prevoznika = db.Column(db.String(100), nullable=False)


class IzletTip(db.Model):
    __tablename__ = "izlet_tip"

    id_tipa_izleta = db.Column(db.Integer, primary_key=True)
    naziv_tipa_izleta = db.Column(db.String(100), nullable=False)


class StatusRezervacije(db.Model):
    __tablename__ = "status_rezervacije"

    id_statusa_rezervacije = db.Column(db.Integer, primary_key=True)
    naziv_statusa_rezervacije = db.Column(db.String(50), nullable=False, unique=True)


class Klijent(db.Model):
    __tablename__ = "klijent"

    # tekstualni primarni ključ: JMBG se upisuje ručno
    jmbg = db.Column(db.String(13), primary_key=True)
    ime_prezime_klijenta = db.Column(db.String(120), nullable=False)
    pol_klijenta = db.Column(db.String(1), nullable=True)
    adresa_klijenta = db.Column(db.String(200), nullable=True)
    datum_rodjenja_klijenta = db.Column(db.Date, nullable=True)
    email_klijenta = db.Column(db.String(120), nullable=True)
    telefon_klijenta = db.Column(db.String(30), nullable=True)


# ======================================================================
# GRUPA 2: prvi strani ključ
# ======================================================================

class Smestaj(db.Model):
    __tablename__ = "smestaj"

    id_smestaja = db.Column(db.Integer, primary_key=True)
    id_partnera = db.Column(db.Integer, db.ForeignKey("turisticki_partner.id_partnera"), nullable=False)
    id_mesta = db.Column(db.Integer, db.ForeignKey("mesto.id_mesta"), nullable=False)
    tip_smestaja = db.Column(db.String(50), nullable=True)
    kategorija_smestaja = db.Column(db.String(50), nullable=True)

    # relationship omogućava smestaj.mesto.naziv_mesta u Jinja šablonu
    partner = db.relationship("TuristickiPartner")
    mesto = db.relationship("Mesto")


class SmestajnaJedinica(db.Model):
    __tablename__ = "smestajna_jedinica"

    __table_args__ = (
        db.UniqueConstraint("id_smestaja", "oznaka_jedinice", name="uq_jedinica_oznaka"),
        db.CheckConstraint("kapacitet_jedinice > 0", name="ck_jedinica_kapacitet"),
    )
    id_jedinice = db.Column(db.Integer, primary_key=True)
    id_smestaja = db.Column(db.Integer, db.ForeignKey("smestaj.id_smestaja"), nullable=False)
    oznaka_jedinice = db.Column(db.String(20), nullable=False)
    tip_jedinice = db.Column(db.String(50), nullable=True)
    kapacitet_jedinice = db.Column(db.Integer, nullable=False)
    opis_jedinice = db.Column(db.Text, nullable=True)

    smestaj = db.relationship("Smestaj")


class Prevoznik(db.Model):
    __tablename__ = "prevoznik"

    id_prevoznika = db.Column(db.Integer, primary_key=True)
    id_tipa_prevoznika = db.Column(db.Integer, db.ForeignKey("prevoznik_tip.id_tipa_prevoznika"), nullable=False)
    id_partnera = db.Column(db.Integer, db.ForeignKey("turisticki_partner.id_partnera"), nullable=False)

    tip = db.relationship("PrevoznikTip")
    partner = db.relationship("TuristickiPartner")


class Vodic(db.Model):
    __tablename__ = "vodic"

    id_vodica = db.Column(db.Integer, primary_key=True)
    id_partnera = db.Column(db.Integer, db.ForeignKey("turisticki_partner.id_partnera"), nullable=False)
    broj_licence_vodica = db.Column(db.String(50), nullable=False)

    partner = db.relationship("TuristickiPartner")


# ======================================================================
# GRUPA 3: dve veze ka istoj tabeli (Prevoz) i Izleti
# ======================================================================

class Prevoz(db.Model):
    __tablename__ = "prevoz"

    __table_args__ = (
        db.CheckConstraint("kapacitet_prevoza > 0", name="ck_prevoz_kapacitet"),
    )
    id_prevoza = db.Column(db.Integer, primary_key=True)
    id_prevoznika = db.Column(db.Integer, db.ForeignKey("prevoznik.id_prevoznika"), nullable=False)
    # dva strana ključa ka istoj tabeli mesto
    id_mesta_polaska = db.Column(db.Integer, db.ForeignKey("mesto.id_mesta"), nullable=False)
    id_mesta_dolaska = db.Column(db.Integer, db.ForeignKey("mesto.id_mesta"), nullable=False)
    datum_polaska_prevoza = db.Column(db.Date, nullable=False)
    vreme_polaska_prevoza = db.Column(db.Time, nullable=False)
    datum_dolaska_prevoza = db.Column(db.Date, nullable=False)
    vreme_dolaska_prevoza = db.Column(db.Time, nullable=False)
    kapacitet_prevoza = db.Column(db.Integer, nullable=False)

    prevoznik = db.relationship("Prevoznik")
    # kad postoje dve veze ka istoj tabeli, mora se navesti koja kolona se koristi
    mesto_polaska = db.relationship("Mesto", foreign_keys=[id_mesta_polaska])
    mesto_dolaska = db.relationship("Mesto", foreign_keys=[id_mesta_dolaska])


class Izleti(db.Model):
    __tablename__ = "izleti"

    __table_args__ = (
        db.CheckConstraint("maksimalan_broj_ucesnika_izleta > 0", name="ck_izlet_kapacitet"),
    )
    id_izleta = db.Column(db.Integer, primary_key=True)
    naziv_izleta = db.Column(db.String(150), nullable=False)
    opis_izleta = db.Column(db.Text, nullable=True)
    datum_izleta = db.Column(db.Date, nullable=False)
    vreme_polaska_izleta = db.Column(db.Time, nullable=False)
    maksimalan_broj_ucesnika_izleta = db.Column(db.Integer, nullable=False)
    id_mesta = db.Column(db.Integer, db.ForeignKey("mesto.id_mesta"), nullable=False)
    id_tipa_izleta = db.Column(db.Integer, db.ForeignKey("izlet_tip.id_tipa_izleta"), nullable=False)
    id_vodica = db.Column(db.Integer, db.ForeignKey("vodic.id_vodica"), nullable=False)
    id_prevoza = db.Column(db.Integer, db.ForeignKey("prevoz.id_prevoza"), nullable=False)
    sifra_zaposlenog = db.Column(db.Integer, db.ForeignKey("zaposleni.sifra_zaposlenog"), nullable=False)

    mesto = db.relationship("Mesto")
    tip = db.relationship("IzletTip")
    zaposleni = db.relationship("Zaposleni")
    vodic = db.relationship("Vodic")
    prevoz = db.relationship("Prevoz")


# ======================================================================
# GRUPA 4: aranžman i vezne tabele (složeni primarni ključ)
# ======================================================================

class AgencijskiAranzman(db.Model):
    __tablename__ = "agencijski_aranzman"

    __table_args__ = (
        db.CheckConstraint("cena_aranzmana > 0", name="ck_aranzman_cena"),
        db.CheckConstraint("datum_zavrsetka_prodaje_aranzmana >= datum_pocetka_prodaje_aranzmana", name="ck_aranzman_prodaja"),
        db.CheckConstraint("datum_povratka_aranzmana >= datum_polaska_aranzmana", name="ck_aranzman_putovanje"),
    )
    id_aranzmana = db.Column(db.Integer, primary_key=True)
    naziv_aranzmana = db.Column(db.String(150), nullable=False)
    opis_aranzmana = db.Column(db.Text, nullable=True)
    id_smestaja = db.Column(db.Integer, db.ForeignKey("smestaj.id_smestaja"), nullable=False)
    cena_aranzmana = db.Column(db.Numeric(10, 2), nullable=False)
    datum_pocetka_prodaje_aranzmana = db.Column(db.Date, nullable=False)
    datum_zavrsetka_prodaje_aranzmana = db.Column(db.Date, nullable=False)
    datum_polaska_aranzmana = db.Column(db.Date, nullable=False)
    datum_povratka_aranzmana = db.Column(db.Date, nullable=False)
    sifra_zaposlenog = db.Column(db.Integer, db.ForeignKey("zaposleni.sifra_zaposlenog"), nullable=False)

    smestaj = db.relationship("Smestaj")
    zaposleni = db.relationship("Zaposleni")
    # redovi iz veznih tabela koji pripadaju ovom aranžmanu
    jedinice = db.relationship("AranzmanJedinice")
    prevozi = db.relationship("AranzmanPrevoz")
    izleti = db.relationship("AranzmanIzleti")


class AranzmanJedinice(db.Model):
    __tablename__ = "aranzman_jedinice"

    # složeni primarni ključ: dve kolone sa primary_key=True
    id_aranzmana = db.Column(db.Integer, db.ForeignKey("agencijski_aranzman.id_aranzmana"), primary_key=True)
    id_jedinice = db.Column(db.Integer, db.ForeignKey("smestajna_jedinica.id_jedinice"), primary_key=True)

    jedinica = db.relationship("SmestajnaJedinica")


class AranzmanPrevoz(db.Model):
    __tablename__ = "aranzman_prevoz"

    id_prevoza = db.Column(db.Integer, db.ForeignKey("prevoz.id_prevoza"), primary_key=True)
    id_aranzmana = db.Column(db.Integer, db.ForeignKey("agencijski_aranzman.id_aranzmana"), primary_key=True)

    prevoz = db.relationship("Prevoz")


class AranzmanIzleti(db.Model):
    __tablename__ = "aranzman_izleti"

    id_izleta = db.Column(db.Integer, db.ForeignKey("izleti.id_izleta"), primary_key=True)
    id_aranzmana = db.Column(db.Integer, db.ForeignKey("agencijski_aranzman.id_aranzmana"), primary_key=True)

    izlet = db.relationship("Izleti")


# ======================================================================
# GRUPA 5: rezervacije
# ======================================================================

class Rezervacija(db.Model):
    __tablename__ = "rezervacija"

    id_rezervacije = db.Column(db.Integer, primary_key=True)
    # nasumičan kod (secrets.token_urlsafe) kojim klijent pristupa svojoj rezervaciji bez prijave
    pristupni_token = db.Column(db.String(64), nullable=False, unique=True)
    datum_rezervacije = db.Column(db.Date, nullable=False)
    id_statusa_rezervacije = db.Column(db.Integer, db.ForeignKey("status_rezervacije.id_statusa_rezervacije"), nullable=False)
    # NOT NULL: svaka rezervacija je dinamička i ima aranžman
    id_aranzmana = db.Column(db.Integer, db.ForeignKey("agencijski_aranzman.id_aranzmana"), nullable=False)
    # popunjavaju se samo pri otkazivanju
    iznos_obestecenja_rezervacije = db.Column(db.Numeric(10, 2), nullable=True)
    osnov_otkaza_rezervacije = db.Column(db.String(255), nullable=True)
    datum_otkaza_rezervacije = db.Column(db.Date, nullable=True)
    # nullable=True: klijent sam pravi rezervaciju, zaposleni se upisuje kad je obradi
    sifra_zaposlenog = db.Column(db.Integer, db.ForeignKey("zaposleni.sifra_zaposlenog"), nullable=True)

    status = db.relationship("StatusRezervacije")
    zaposleni = db.relationship("Zaposleni")
    aranzman = db.relationship("AgencijskiAranzman")
    # putnici u rezervaciji (redovi iz klijent_rezervacija)
    putnici = db.relationship("KlijentRezervacija")


class KlijentRezervacija(db.Model):
    __tablename__ = "klijent_rezervacija"

    jmbg = db.Column(db.String(13), db.ForeignKey("klijent.jmbg"), primary_key=True)
    id_rezervacije = db.Column(db.Integer, db.ForeignKey("rezervacija.id_rezervacije"), primary_key=True)
    nosilac_rezervacije = db.Column(db.Boolean, nullable=False, default=False)

    klijent = db.relationship("Klijent")