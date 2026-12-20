from flask import Blueprint, render_template, session, redirect, url_for, request, flash
from datetime import datetime
from decimal import Decimal, InvalidOperation
from sqlalchemy.exc import SQLAlchemyError
from models import (
    db,
    AgencijskiAranzman,
    Mesto,
    TuristickiPartner,
    Smestaj,
    SmestajnaJedinica,
    Prevoznik,
    PrevoznikTip,
    Prevoz,
    Izleti,
    IzletTip,
    Vodic,
    AranzmanJedinice,
    AranzmanPrevoz,
    AranzmanIzleti,
    Rezervacija,
    StatusRezervacije
)



employee_bp = Blueprint(
    "employee",
    __name__,
    url_prefix="/employee"
)


@employee_bp.route("/")
def dashboard():

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    danas = datetime.now().date()

    ukupno_rezervacija = Rezervacija.query.count()

    status_kreirana = StatusRezervacije.query.filter_by(
        naziv_statusa_rezervacije="Kreirana"
    ).first()

    nove_rezervacije = 0

    if status_kreirana:
        nove_rezervacije = Rezervacija.query.filter_by(
            id_statusa_rezervacije=status_kreirana.id_statusa_rezervacije
        ).count()

    aktivni_aranzmani = AgencijskiAranzman.query.filter(
        AgencijskiAranzman.datum_pocetka_prodaje_aranzmana <= danas,
        AgencijskiAranzman.datum_zavrsetka_prodaje_aranzmana >= danas
    ).count()

    return render_template(
        "employee/dashboard.html",
        ukupno_rezervacija=ukupno_rezervacija,
        nove_rezervacije=nove_rezervacije,
        aktivni_aranzmani=aktivni_aranzmani
    )

@employee_bp.route("/reservations")
def reservations():

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    rezervacije = Rezervacija.query.order_by(
        Rezervacija.datum_rezervacije.desc()
    ).all()

    return render_template(
        "employee/reservations.html",
        rezervacije=rezervacije
    )

@employee_bp.route("/arrangements")
def arrangements():

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    aranzmani = AgencijskiAranzman.query.order_by(
        AgencijskiAranzman.datum_polaska_aranzmana.asc()
    ).all()
    return render_template(
        "employee/arrangements.html",
        aranzmani=aranzmani
    )

@employee_bp.route("/arrangements/new")
def new_arrangement():

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    smestaji = Smestaj.query.all()

    prevozi = Prevoz.query.order_by(
        Prevoz.datum_polaska_prevoza.asc()
    ).all()

    izleti = Izleti.query.order_by(
        Izleti.datum_izleta.asc()
    ).all()

    jedinice = SmestajnaJedinica.query.order_by(
        SmestajnaJedinica.oznaka_jedinice.asc()
    ).all()

    return render_template(
        "employee/arrangement_form.html",
        smestaji=smestaji,
        prevozi=prevozi,
        izleti=izleti,
        jedinice=jedinice,
    )


@employee_bp.route("/arrangements/new", methods=["POST"])
def add_arrangement():

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    naziv = request.form.get("naziv_aranzmana", "").strip()
    opis = request.form.get("opis_aranzmana", "").strip()
    cena = request.form.get("cena_aranzmana", "").strip()
    id_smestaja = request.form.get("id_smestaja", type=int)
    datum_pocetka = request.form.get("datum_pocetka_prodaje_aranzmana")
    datum_zavrsetka = request.form.get("datum_zavrsetka_prodaje_aranzmana")
    datum_polaska = request.form.get("datum_polaska_aranzmana")
    datum_povratka = request.form.get("datum_povratka_aranzmana")
    id_prevoza = request.form.getlist("prevozi", type=int)
    id_izleta = request.form.getlist("izleti", type=int)
    id_jedinice = request.form.getlist("jedinice", type=int)

    if (
        not id_jedinice
        or not naziv
        or not cena
        or id_smestaja is None
        or not datum_pocetka
        or not datum_zavrsetka
        or not datum_polaska
        or not datum_povratka
    ):
        flash("Morate popuniti obavezna polja.", "error")
        return redirect(url_for("employee.new_arrangement"))

    if len(naziv) > 150:
        flash("Naziv aranžmana ne sme biti duži od 150 karaktera.", "error")
        return redirect(url_for("employee.new_arrangement"))

    try:
        cena = Decimal(cena)

        datum_pocetka = datetime.strptime(datum_pocetka, "%Y-%m-%d").date()
        datum_zavrsetka = datetime.strptime(datum_zavrsetka, "%Y-%m-%d").date()
        datum_polaska = datetime.strptime(datum_polaska, "%Y-%m-%d").date()
        datum_povratka = datetime.strptime(datum_povratka, "%Y-%m-%d").date()

    except (ValueError, TypeError, InvalidOperation):
        flash("Proverite unetu cenu i datume.", "error")
        return redirect(url_for("employee.new_arrangement"))

    if cena <= 0:
        flash("Cena aranžmana mora biti veća od nule.", "error")
        return redirect(url_for("employee.new_arrangement"))

    if (
        datum_pocetka > datum_zavrsetka
        or datum_zavrsetka > datum_polaska
        or datum_polaska > datum_povratka
    ):
        flash("Uneti datumi nisu ispravni.", "error")
        return redirect(url_for("employee.new_arrangement"))

    smestaj = Smestaj.query.filter_by(
        id_smestaja=id_smestaja
    ).first()

    jedinice = SmestajnaJedinica.query.filter(
        SmestajnaJedinica.id_jedinice.in_(id_jedinice),
        SmestajnaJedinica.id_smestaja == id_smestaja
    ).all()

    prevozi = Prevoz.query.filter(
        Prevoz.id_prevoza.in_(id_prevoza)
    ).all()

    izleti = Izleti.query.filter(
        Izleti.id_izleta.in_(id_izleta)
    ).all()

    if (
        smestaj is None
        or len(prevozi) != len(id_prevoza)
        or len(izleti) != len(id_izleta)
        or len(jedinice) != len(id_jedinice)
    ):
        flash("Izabrani podaci ne postoje u bazi.", "error")
        return redirect(url_for("employee.new_arrangement"))

    try:
        postoji = AgencijskiAranzman.query.filter(
            db.func.lower(AgencijskiAranzman.naziv_aranzmana) == naziv.lower(),
            AgencijskiAranzman.id_smestaja == id_smestaja,
            AgencijskiAranzman.datum_polaska_aranzmana == datum_polaska,
            AgencijskiAranzman.datum_povratka_aranzmana == datum_povratka
        ).first()

        if postoji:
            flash("Aranžman sa istim nazivom, smeštajem i datumima već postoji.", "error")
            return redirect(url_for("employee.new_arrangement"))

        novi_aranzman = AgencijskiAranzman(
            naziv_aranzmana=naziv,
            opis_aranzmana=opis or None,
            id_smestaja=smestaj.id_smestaja,
            cena_aranzmana=cena,
            datum_pocetka_prodaje_aranzmana=datum_pocetka,
            datum_zavrsetka_prodaje_aranzmana=datum_zavrsetka,
            datum_polaska_aranzmana=datum_polaska,
            datum_povratka_aranzmana=datum_povratka,
            sifra_zaposlenog=session["employee_id"]
        )

        db.session.add(novi_aranzman)
        db.session.flush()

        for jedinica in jedinice:
            db.session.add(AranzmanJedinice(
                id_aranzmana=novi_aranzman.id_aranzmana,
                id_jedinice=jedinica.id_jedinice
            ))

        for prevoz in prevozi:
            db.session.add(AranzmanPrevoz(
                id_aranzmana=novi_aranzman.id_aranzmana,
                id_prevoza=prevoz.id_prevoza
            ))

        for izlet in izleti:
            db.session.add(AranzmanIzleti(
                id_aranzmana=novi_aranzman.id_aranzmana,
                id_izleta=izlet.id_izleta
            ))

        db.session.commit()

    except SQLAlchemyError:
        db.session.rollback()
        flash("Greška prilikom kreiranja aranžmana.", "error")
        return redirect(url_for("employee.new_arrangement"))

    flash("Novi aranžman je uspešno kreiran.", "success")

    return redirect(url_for("employee.arrangements"), code=303)

@employee_bp.route("/arrangements/<int:id_aranzmana>/delete", methods=["POST"])
def delete_arrangement(id_aranzmana):

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    aranzman = AgencijskiAranzman.query.filter_by(
        id_aranzmana=id_aranzmana
    ).first()

    if aranzman is None:
        flash("Aranžman ne postoji.", "error")
        return redirect(url_for("employee.arrangements"))

    rezervacija = Rezervacija.query.filter_by(
        id_aranzmana=id_aranzmana
    ).first()

    if rezervacija is not None:
        flash("Nije moguće obrisati aranžman koji ima rezervacije.", "error")
        return redirect(url_for("employee.arrangements"))

    try:

        AranzmanJedinice.query.filter_by(
            id_aranzmana=id_aranzmana
        ).delete()

        AranzmanPrevoz.query.filter_by(
            id_aranzmana=id_aranzmana
        ).delete()

        AranzmanIzleti.query.filter_by(
            id_aranzmana=id_aranzmana
        ).delete()

        AgencijskiAranzman.query.filter_by(
            id_aranzmana=id_aranzmana
        ).delete()

        db.session.commit()

    except SQLAlchemyError:
        db.session.rollback()
        flash("Greška prilikom brisanja aranžmana.", "error")
        return redirect(url_for("employee.arrangements"))

    flash("Aranžman je uspešno obrisan.", "success")

    return redirect(url_for("employee.arrangements"), code=303)

@employee_bp.route("/catalog")
def catalog():

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    mesta = Mesto.query.order_by(
        Mesto.naziv_mesta.asc()
    ).all()

    smestaji = Smestaj.query.all()

    jedinice = SmestajnaJedinica.query.all()

    prevoznici = Prevoznik.query.all()

    tipovi_prevoznika = PrevoznikTip.query.all()

    prevozi = Prevoz.query.order_by(
        Prevoz.datum_polaska_prevoza.asc()
    ).all()

    izleti = Izleti.query.order_by(
        Izleti.datum_izleta.asc()
    ).all()

    tipovi_izleta = IzletTip.query.all()

    vodici = Vodic.query.all()

    return render_template(
        "employee/catalog.html",
        mesta=mesta,
        smestaji=smestaji,
        jedinice=jedinice,
        prevozi=prevozi,
        izleti=izleti,
        prevoznici=prevoznici,
        tipovi_prevoznika=tipovi_prevoznika,
        tipovi_izleta=tipovi_izleta,
        vodici=vodici
    )

@employee_bp.route("/catalog/places", methods=["POST"])
def add_place():

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    naziv_mesta = request.form.get("naziv_mesta", "").strip()
    drzava_mesta = request.form.get("drzava_mesta", "").strip()

    if not naziv_mesta or not drzava_mesta:
        flash("Morate uneti naziv mesta i državu.", "error")
        return redirect(url_for("employee.catalog"))

    if len(naziv_mesta) > 100 or len(drzava_mesta) > 100:
        flash("Naziv mesta i države ne smeju biti duži od 100 karaktera.", "error")
        return redirect(url_for("employee.catalog"))

    try:
        postoji = Mesto.query.filter_by(
            naziv_mesta=naziv_mesta,
            drzava_mesta=drzava_mesta
        ).first()

        if postoji:
            flash("Navedeno mesto već postoji u katalogu.", "error")
            return redirect(url_for("employee.catalog"))

        novo_mesto = Mesto(
            naziv_mesta=naziv_mesta,
            drzava_mesta=drzava_mesta
        )

        db.session.add(novo_mesto)
        db.session.commit()

    except SQLAlchemyError:
        db.session.rollback()
        flash("Greška prilikom dodavanja mesta u katalog.", "error")
        return redirect(url_for("employee.catalog"))

    flash("Novo mesto je uspešno dodato.", "success")
    return redirect(url_for("employee.catalog"), code=303)

@employee_bp.route("/catalog/carriers", methods=["POST"])
def add_carrier():

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    naziv_partnera = request.form.get("naziv_partnera", "").strip()
    adresa_partnera = request.form.get("adresa_partnera", "").strip()
    telefon_partnera = request.form.get("telefon_partnera", "").strip()
    email_partnera = request.form.get("email_partnera", "").strip()
    id_tipa_prevoznika = request.form.get("id_tipa_prevoznika", type=int)

    if not naziv_partnera or id_tipa_prevoznika is None:
        flash("Morate uneti naziv kompanije i tip prevoznika.", "error")
        return redirect(url_for("employee.catalog"))

    if (
        len(naziv_partnera) > 150
        or len(adresa_partnera) > 200
        or len(telefon_partnera) > 30
        or len(email_partnera) > 120
    ):
        flash("Neki od unetih podataka premašuje dozvoljenu dužinu.", "error")
        return redirect(url_for("employee.catalog"))

    tip = PrevoznikTip.query.filter_by(
        id_tipa_prevoznika=id_tipa_prevoznika
    ).first()

    if tip is None:
        flash("Izabrani tip prevoznika ne postoji.", "error")
        return redirect(url_for("employee.catalog"))

    postoji = TuristickiPartner.query.filter_by(
        naziv_partnera=naziv_partnera,
        vrsta_partnera="Prevoznik"
    ).first()

    if postoji:
        flash("Ovaj prevoznik već postoji u katalogu.", "error")
        return redirect(url_for("employee.catalog"))

    try:
        novi_partner = TuristickiPartner(
            naziv_partnera=naziv_partnera,
            adresa_partnera=adresa_partnera or None,
            telefon_partnera=telefon_partnera or None,
            email_partnera=email_partnera or None,
            vrsta_partnera="Prevoznik",
            sifra_zaposlenog=session["employee_id"]
        )

        db.session.add(novi_partner)
        db.session.flush()

        novi_prevoznik = Prevoznik(
            id_partnera=novi_partner.id_partnera,
            id_tipa_prevoznika=tip.id_tipa_prevoznika
        )

        db.session.add(novi_prevoznik)
        db.session.commit()

    except SQLAlchemyError:
        db.session.rollback()
        flash("Greška prilikom dodavanja prevoznika.", "error")
        return redirect(url_for("employee.catalog"))
    flash("Novi prevoznik je uspešno dodat.", "success")
    return redirect(url_for("employee.catalog"), code=303)


@employee_bp.route("/catalog/accommodations", methods=["POST"])
def add_accommodation():

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    naziv_smestaja = request.form.get("naziv_smestaja", "").strip()
    adresa_smestaja = request.form.get("adresa_smestaja", "").strip()
    telefon_smestaja = request.form.get("telefon_smestaja", "").strip()
    email_smestaja = request.form.get("email_smestaja", "").strip()
    tip_smestaja = request.form.get("tip_smestaja", "").strip()
    kategorija_smestaja = request.form.get("kategorija_smestaja", "").strip()
    id_mesta = request.form.get("id_mesta", type=int)

    if not naziv_smestaja or id_mesta is None:
        flash("Morate uneti naziv objekta i izabrati mesto.", "error")
        return redirect(url_for("employee.catalog"))

    if (
        len(naziv_smestaja) > 150
        or len(adresa_smestaja) > 200
        or len(telefon_smestaja) > 30
        or len(email_smestaja) > 120
        or len(tip_smestaja) > 50
        or len(kategorija_smestaja) > 50
    ):
        flash("Neki od unetih podataka premašuje dozvoljenu dužinu.", "error")
        return redirect(url_for("employee.catalog"))

    try:
        mesto = Mesto.query.filter_by(id_mesta=id_mesta).first()

        if mesto is None:
            flash("Izabrano mesto ne postoji.", "error")
            return redirect(url_for("employee.catalog"))

        partner = TuristickiPartner.query.filter_by(
            naziv_partnera=naziv_smestaja,
            vrsta_partnera="Smeštaj"
        ).first()

        if partner is not None:

            smestaj = Smestaj.query.filter_by(
                id_partnera=partner.id_partnera
            ).first()

            if smestaj is not None:
                flash("Ovaj smeštaj već postoji u katalogu.", "error")
                return redirect(url_for("employee.catalog"))

        if partner is None:

            partner = TuristickiPartner(
                naziv_partnera=naziv_smestaja,
                adresa_partnera=adresa_smestaja or None,
                telefon_partnera=telefon_smestaja or None,
                email_partnera=email_smestaja or None,
                vrsta_partnera="Smeštaj",
                sifra_zaposlenog=session["employee_id"]
            )

            db.session.add(partner)
            db.session.flush()

        novi_smestaj = Smestaj(
            id_partnera=partner.id_partnera,
            id_mesta=mesto.id_mesta,
            tip_smestaja=tip_smestaja or None,
            kategorija_smestaja=kategorija_smestaja or None
        )

        db.session.add(novi_smestaj)
        db.session.commit()

    except SQLAlchemyError:
        db.session.rollback()
        flash("Greška prilikom dodavanja smeštaja.", "error")
        return redirect(url_for("employee.catalog"))

    flash("Novi smeštaj je uspešno dodat.", "success")
    return redirect(url_for("employee.catalog"), code=303)

@employee_bp.route("/catalog/units", methods=["POST"])
def add_accommodation_unit():

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    id_smestaja = request.form.get("id_smestaja", type=int)
    oznaka_jedinice = request.form.get("oznaka_jedinice", "").strip()
    tip_jedinice = request.form.get("tip_jedinice", "").strip()
    kapacitet_jedinice = request.form.get("kapacitet_jedinice", type=int)
    opis_jedinice = request.form.get("opis_jedinice", "").strip()

    if (
        id_smestaja is None
        or not oznaka_jedinice
        or kapacitet_jedinice is None
    ):
        flash("Morate popuniti sva obavezna polja.", "error")
        return redirect(url_for("employee.catalog"))

    
    if len(oznaka_jedinice) > 20 or len(tip_jedinice) > 50:
        flash("Uneti podaci premašuju dozvoljenu dužinu.", "error")
        return redirect(url_for("employee.catalog"))

    
    if kapacitet_jedinice <= 0:
        flash("Kapacitet jedinice mora biti veći od nule.", "error")
        return redirect(url_for("employee.catalog"))

    try:
        smestaj = Smestaj.query.filter_by(
            id_smestaja=id_smestaja
        ).first()

        if smestaj is None:
            flash("Izabrani smeštaj ne postoji.", "error")
            return redirect(url_for("employee.catalog"))

        postoji = SmestajnaJedinica.query.filter_by(
            id_smestaja=id_smestaja,
            oznaka_jedinice=oznaka_jedinice
        ).first()

        if postoji:
            flash("Jedinica sa ovom oznakom već postoji u izabranom smeštaju.", "error")
            return redirect(url_for("employee.catalog"))

        nova_jedinica = SmestajnaJedinica(
            id_smestaja=smestaj.id_smestaja,
            oznaka_jedinice=oznaka_jedinice,
            tip_jedinice=tip_jedinice or None,
            kapacitet_jedinice=kapacitet_jedinice,
            opis_jedinice=opis_jedinice or None
        )
        db.session.add(nova_jedinica)
        db.session.commit()

    except SQLAlchemyError:
        db.session.rollback()
        flash("Greška prilikom dodavanja smeštajne jedinice.", "error")
        return redirect(url_for("employee.catalog"))

    flash("Smeštajna jedinica je uspešno dodata.", "success")
    return redirect(url_for("employee.catalog"), code=303)

@employee_bp.route("/catalog/transports", methods=["POST"])
def add_transport():

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    id_prevoznika = request.form.get("id_prevoznika", type=int)
    id_mesta_polaska = request.form.get("id_mesta_polaska", type=int)
    id_mesta_dolaska = request.form.get("id_mesta_dolaska", type=int)
    datum_polaska = request.form.get("datum_polaska_prevoza", "").strip()
    vreme_polaska = request.form.get("vreme_polaska_prevoza", "").strip()
    datum_dolaska = request.form.get("datum_dolaska_prevoza", "").strip()
    vreme_dolaska = request.form.get("vreme_dolaska_prevoza", "").strip()
    kapacitet = request.form.get("kapacitet_prevoza", type=int)

    if (
        id_prevoznika is None
        or id_mesta_polaska is None
        or id_mesta_dolaska is None
        or not datum_polaska
        or not vreme_polaska
        or not datum_dolaska
        or not vreme_dolaska
        or kapacitet is None
    ):
        flash("Morate popuniti sva obavezna polja.", "error")
        return redirect(url_for("employee.catalog"))

    if kapacitet <= 0:
        flash("Kapacitet prevoza mora biti veći od nule.", "error")
        return redirect(url_for("employee.catalog"))

    try:
        polazak = datetime.strptime(
            f"{datum_polaska} {vreme_polaska}",
            "%Y-%m-%d %H:%M"
        )

        dolazak = datetime.strptime(
            f"{datum_dolaska} {vreme_dolaska}",
            "%Y-%m-%d %H:%M"
        )

    except ValueError:
        flash("Uneti datumi ili vremena nisu ispravni.", "error")
        return redirect(url_for("employee.catalog"))

    if dolazak <= polazak:
        flash("Dolazak mora biti nakon polaska.", "error")
        return redirect(url_for("employee.catalog"))

    try:
        prevoznik = Prevoznik.query.filter_by(
            id_prevoznika=id_prevoznika
        ).first()

        if prevoznik is None:
            flash("Izabrani prevoznik ne postoji.", "error")
            return redirect(url_for("employee.catalog"))

        
        mesto_polaska = Mesto.query.filter_by(
            id_mesta=id_mesta_polaska
        ).first()

        if mesto_polaska is None:
            flash("Izabrano mesto polaska ne postoji.", "error")
            return redirect(url_for("employee.catalog"))

        
        mesto_dolaska = Mesto.query.filter_by(
            id_mesta=id_mesta_dolaska
        ).first()

        if mesto_dolaska is None:
            flash("Izabrano mesto dolaska ne postoji.", "error")
            return redirect(url_for("employee.catalog"))

        postoji = Prevoz.query.filter_by(
            id_prevoznika=id_prevoznika,
            id_mesta_polaska=id_mesta_polaska,
            id_mesta_dolaska=id_mesta_dolaska,
            datum_polaska_prevoza=polazak.date(),
            vreme_polaska_prevoza=polazak.time()
        ).first()

        if postoji:
            flash("Ovaj prevoz već postoji u katalogu.", "error")
            return redirect(url_for("employee.catalog"))

        novi_prevoz = Prevoz(
            id_prevoznika=prevoznik.id_prevoznika,
            id_mesta_polaska=mesto_polaska.id_mesta,
            id_mesta_dolaska=mesto_dolaska.id_mesta,
            datum_polaska_prevoza=polazak.date(),
            vreme_polaska_prevoza=polazak.time(),
            datum_dolaska_prevoza=dolazak.date(),
            vreme_dolaska_prevoza=dolazak.time(),
            kapacitet_prevoza=kapacitet
        )

        db.session.add(novi_prevoz)
        db.session.commit()

    except SQLAlchemyError:
        db.session.rollback()
        flash("Greška prilikom dodavanja prevoza.", "error")
        return redirect(url_for("employee.catalog"))

    flash("Novi prevoz je uspešno dodat.", "success")
    return redirect(url_for("employee.catalog"), code=303)

@employee_bp.route("/catalog/excursions", methods=["POST"])
def add_excursion():

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    naziv_izleta = request.form.get("naziv_izleta", "").strip()
    opis_izleta = request.form.get("opis_izleta", "").strip()
    datum_izleta = request.form.get("datum_izleta", "").strip()
    vreme_polaska = request.form.get("vreme_polaska_izleta", "").strip()
    maksimalan_broj_ucesnika = request.form.get("maksimalan_broj_ucesnika_izleta",type=int)
    id_mesta = request.form.get("id_mesta", type=int)
    id_tipa_izleta = request.form.get("id_tipa_izleta", type=int)
    id_vodica = request.form.get("id_vodica", type=int)
    id_prevoza = request.form.get("id_prevoza", type=int)

    if (
        not naziv_izleta
        or not datum_izleta
        or not vreme_polaska
        or maksimalan_broj_ucesnika is None
        or id_mesta is None
        or id_tipa_izleta is None
        or id_vodica is None
        or id_prevoza is None
    ):
        flash("Morate popuniti sva obavezna polja.", "error")
        return redirect(url_for("employee.catalog"))

    if len(naziv_izleta) > 150:
        flash("Naziv izleta ne sme biti duži od 150 karaktera.", "error")
        return redirect(url_for("employee.catalog"))

    if maksimalan_broj_ucesnika <= 0:
        flash("Maksimalan broj učesnika mora biti veći od nule.", "error")
        return redirect(url_for("employee.catalog"))

    try:
        datum_vreme_izleta = datetime.strptime(
            f"{datum_izleta} {vreme_polaska}",
            "%Y-%m-%d %H:%M"
        )

    except ValueError:
        flash("Uneti datum ili vreme izleta nisu ispravni.", "error")
        return redirect(url_for("employee.catalog"))

    try:
        mesto = Mesto.query.filter_by(
            id_mesta=id_mesta
        ).first()

        if mesto is None:
            flash("Izabrano mesto ne postoji.", "error")
            return redirect(url_for("employee.catalog"))

        tip = IzletTip.query.filter_by(
            id_tipa_izleta=id_tipa_izleta
        ).first()

        if tip is None:
            flash("Izabrani tip izleta ne postoji.", "error")
            return redirect(url_for("employee.catalog"))

        vodic = Vodic.query.filter_by(
            id_vodica=id_vodica
        ).first()

        if vodic is None:
            flash("Izabrani vodič ne postoji.", "error")
            return redirect(url_for("employee.catalog"))

        prevoz = Prevoz.query.filter_by(
            id_prevoza=id_prevoza
        ).first()

        if prevoz is None:
            flash("Izabrani prevoz ne postoji.", "error")
            return redirect(url_for("employee.catalog"))

        if maksimalan_broj_ucesnika > prevoz.kapacitet_prevoza:
            flash(
                "Broj učesnika izleta ne može biti veći od kapaciteta prevoza.",
                "error"
            )
            return redirect(url_for("employee.catalog"))

        novi_izlet = Izleti(
            naziv_izleta=naziv_izleta,
            opis_izleta=opis_izleta or None,
            datum_izleta=datum_vreme_izleta.date(),
            vreme_polaska_izleta=datum_vreme_izleta.time(),
            maksimalan_broj_ucesnika_izleta=maksimalan_broj_ucesnika,
            id_mesta=mesto.id_mesta,
            id_tipa_izleta=tip.id_tipa_izleta,
            id_vodica=vodic.id_vodica,
            id_prevoza=prevoz.id_prevoza,
            sifra_zaposlenog=session["employee_id"]
        )
        db.session.add(novi_izlet)
        db.session.commit()

    except SQLAlchemyError:
        db.session.rollback()
        flash("Greška prilikom dodavanja izleta.", "error")
        return redirect(url_for("employee.catalog"))

    flash("Novi izlet je uspešno dodat.", "success")
    return redirect(url_for("employee.catalog"), code=303)

@employee_bp.route("/catalog/guides", methods=["POST"])
def add_guide():

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    naziv_vodica = request.form.get("naziv_vodica", "").strip()
    broj_licence = request.form.get("broj_licence_vodica", "").strip()

    if not naziv_vodica or not broj_licence:
        flash("Morate uneti ime vodiča i broj licence.", "error")
        return redirect(url_for("employee.catalog"))

    if len(naziv_vodica) > 150 or len(broj_licence) > 50:
        flash("Uneti podaci premašuju dozvoljenu dužinu.", "error")
        return redirect(url_for("employee.catalog"))

    postoji = Vodic.query.filter_by(
        broj_licence_vodica=broj_licence
    ).first()

    if postoji:
        flash("Vodič sa ovom licencom već postoji.", "error")
        return redirect(url_for("employee.catalog"))

    try:

        novi_partner = TuristickiPartner(
            naziv_partnera=naziv_vodica,
            vrsta_partnera="Vodic",
            sifra_zaposlenog=session["employee_id"]
        )

        db.session.add(novi_partner)
        db.session.flush()

        novi_vodic = Vodic(
            id_partnera=novi_partner.id_partnera,
            broj_licence_vodica=broj_licence
        )

        db.session.add(novi_vodic)
        db.session.commit()

    except SQLAlchemyError:
        db.session.rollback()
        flash("Greška prilikom dodavanja vodiča.", "error")
        return redirect(url_for("employee.catalog"))

    flash("Novi vodič je uspešno dodat.", "success")
    return redirect(url_for("employee.catalog"), code=303)


@employee_bp.route("/arrangements/<int:id_aranzmana>/edit")
def edit_arrangement(id_aranzmana):

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    aranzman = AgencijskiAranzman.query.filter_by(
        id_aranzmana=id_aranzmana
    ).first()

    if aranzman is None:
        flash("Aranžman ne postoji.", "error")
        return redirect(url_for("employee.arrangements"))

    rezervacija = Rezervacija.query.filter_by(
        id_aranzmana=id_aranzmana
    ).first()

    if rezervacija is not None:
        flash("Aranžman koji ima rezervaciju nije moguće menjati.", "error")
        return redirect(url_for("employee.arrangements"))

    smestaji = Smestaj.query.all()

    prevozi = Prevoz.query.order_by(
        Prevoz.datum_polaska_prevoza.asc()
    ).all()

    izleti = Izleti.query.order_by(
        Izleti.datum_izleta.asc()
    ).all()

    jedinice = SmestajnaJedinica.query.order_by(
        SmestajnaJedinica.oznaka_jedinice.asc()
    ).all()

    izabrani_prevozi = []

    for red in aranzman.prevozi:
        izabrani_prevozi.append(red.id_prevoza)

    izabrani_izleti = []

    for red in aranzman.izleti:
        izabrani_izleti.append(red.id_izleta)

    izabrane_jedinice = []

    for red in aranzman.jedinice:
        izabrane_jedinice.append(red.id_jedinice)

    return render_template(
        "employee/arrangement_edit_form.html",
        aranzman=aranzman,
        smestaji=smestaji,
        prevozi=prevozi,
        izleti=izleti,
        izabrani_prevozi=izabrani_prevozi,
        izabrani_izleti=izabrani_izleti,
        jedinice=jedinice,
        izabrane_jedinice=izabrane_jedinice
    )


@employee_bp.route("/arrangements/<int:id_aranzmana>/edit", methods=["POST"])
def update_arrangement(id_aranzmana):

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    aranzman = AgencijskiAranzman.query.filter_by(
        id_aranzmana=id_aranzmana
    ).first()

    if aranzman is None:
        flash("Aranžman ne postoji.", "error")
        return redirect(url_for("employee.arrangements"))

    rezervacija = Rezervacija.query.filter_by(
        id_aranzmana=id_aranzmana
    ).first()

    if rezervacija is not None:
        flash("Aranžman koji ima rezervaciju nije moguće menjati.", "error")
        return redirect(url_for("employee.arrangements"))

    naziv = request.form.get("naziv_aranzmana", "").strip()
    opis = request.form.get("opis_aranzmana", "").strip()
    cena = request.form.get("cena_aranzmana", "").strip()
    id_smestaja = request.form.get("id_smestaja", type=int)
    datum_pocetka = request.form.get("datum_pocetka_prodaje_aranzmana")
    datum_zavrsetka = request.form.get("datum_zavrsetka_prodaje_aranzmana")
    datum_polaska = request.form.get("datum_polaska_aranzmana")
    datum_povratka = request.form.get("datum_povratka_aranzmana")
    id_prevoza = request.form.getlist("prevozi", type=int)
    id_izleta = request.form.getlist("izleti", type=int)
    id_jedinice = request.form.getlist("jedinice", type=int)

    if (
        not naziv
        or not cena
        or id_smestaja is None
        or not datum_pocetka
        or not datum_zavrsetka
        or not datum_polaska
        or not datum_povratka
        or not id_jedinice
    ):
        flash("Morate popuniti obavezna polja.", "error")
        return redirect(url_for(
            "employee.edit_arrangement",
            id_aranzmana=id_aranzmana
        ))

    if len(naziv) > 150:
        flash("Naziv aranžmana ne sme biti duži od 150 karaktera.", "error")
        return redirect(url_for(
            "employee.edit_arrangement",
            id_aranzmana=id_aranzmana
        ))

    try:
        cena = Decimal(cena)

        datum_pocetka = datetime.strptime(
            datum_pocetka, "%Y-%m-%d"
        ).date()

        datum_zavrsetka = datetime.strptime(
            datum_zavrsetka, "%Y-%m-%d"
        ).date()

        datum_polaska = datetime.strptime(
            datum_polaska, "%Y-%m-%d"
        ).date()

        datum_povratka = datetime.strptime(
            datum_povratka, "%Y-%m-%d"
        ).date()

    except (ValueError, InvalidOperation, TypeError):
        flash("Proverite unetu cenu i datume.", "error")
        return redirect(url_for(
            "employee.edit_arrangement",
            id_aranzmana=id_aranzmana
        ))

    if cena <= 0:
        flash("Cena aranžmana mora biti veća od nule.", "error")
        return redirect(url_for(
            "employee.edit_arrangement",
            id_aranzmana=id_aranzmana
        ))

    if (
    datum_pocetka > datum_zavrsetka
    or datum_zavrsetka > datum_polaska
    or datum_polaska > datum_povratka
        ):
        flash("Uneti datumi nisu ispravni.", "error")
        return redirect(url_for(
            "employee.edit_arrangement",
            id_aranzmana=id_aranzmana
        ))

    smestaj = Smestaj.query.filter_by(
        id_smestaja=id_smestaja
    ).first()

    jedinice = SmestajnaJedinica.query.filter(
        SmestajnaJedinica.id_jedinice.in_(id_jedinice),
        SmestajnaJedinica.id_smestaja == id_smestaja
    ).all()

    prevozi = Prevoz.query.filter(
        Prevoz.id_prevoza.in_(id_prevoza)
    ).all()

    izleti = Izleti.query.filter(
        Izleti.id_izleta.in_(id_izleta)
    ).all()

    if (
        smestaj is None
        or len(prevozi) != len(id_prevoza)
        or len(izleti) != len(id_izleta)
        or len(jedinice) != len(id_jedinice)
    ):
        flash("Izabrani podaci ne postoje u bazi.", "error")
        return redirect(url_for(
            "employee.edit_arrangement",
            id_aranzmana=id_aranzmana
        ))
    postoji = AgencijskiAranzman.query.filter(
        db.func.lower(AgencijskiAranzman.naziv_aranzmana) == naziv.lower(),
        AgencijskiAranzman.id_smestaja == smestaj.id_smestaja,
        AgencijskiAranzman.datum_polaska_aranzmana == datum_polaska,
        AgencijskiAranzman.datum_povratka_aranzmana == datum_povratka,
        AgencijskiAranzman.id_aranzmana != id_aranzmana
    ).first()

    if postoji:
        flash("Aranžman sa istim nazivom, smeštajem i datumima već postoji.", "error")
        return redirect(url_for(
            "employee.edit_arrangement",
            id_aranzmana=id_aranzmana
    ))

    try:

        aranzman.naziv_aranzmana = naziv
        aranzman.opis_aranzmana = opis or None
        aranzman.id_smestaja = smestaj.id_smestaja
        aranzman.cena_aranzmana = cena
        aranzman.datum_pocetka_prodaje_aranzmana = datum_pocetka
        aranzman.datum_zavrsetka_prodaje_aranzmana = datum_zavrsetka
        aranzman.datum_polaska_aranzmana = datum_polaska
        aranzman.datum_povratka_aranzmana = datum_povratka

        for red in aranzman.prevozi:
            db.session.delete(red)

        for red in aranzman.izleti:
            db.session.delete(red)

        for red in aranzman.jedinice:
            db.session.delete(red)

        db.session.flush()

        for jedinica in jedinice:

            db.session.add(AranzmanJedinice(
                id_aranzmana=aranzman.id_aranzmana,
                id_jedinice=jedinica.id_jedinice
            ))

        for prevoz in prevozi:

            db.session.add(AranzmanPrevoz(
                id_aranzmana=aranzman.id_aranzmana,
                id_prevoza=prevoz.id_prevoza
            ))

        for izlet in izleti:

            db.session.add(AranzmanIzleti(
                id_aranzmana=aranzman.id_aranzmana,
                id_izleta=izlet.id_izleta
            ))

        db.session.commit()

    except SQLAlchemyError:
        db.session.rollback()
        flash("Greška prilikom izmene aranžmana.", "error")
        return redirect(url_for(
            "employee.edit_arrangement",
            id_aranzmana=id_aranzmana
        ))

    flash("Aranžman je uspešno izmenjen.", "success")
    return redirect(url_for("employee.arrangements"), code=303)
