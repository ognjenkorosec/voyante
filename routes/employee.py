from flask import Blueprint, render_template, session, redirect, url_for, request, flash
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
    AranzmanIzleti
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

    return render_template("employee/dashboard.html")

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
        Prevoz.datum_polaska_prevoza.asc(),
        Prevoz.vreme_polaska_prevoza.asc()
    ).all()

    izleti = Izleti.query.order_by(
        Izleti.datum_izleta.asc(),
        Izleti.vreme_polaska_izleta.asc()
    ).all()

    return render_template(
        "employee/arrangement_form.html",
        smestaji=smestaji,
        prevozi=prevozi,
        izleti=izleti
    )

@employee_bp.route("/catalog")
def catalog():

    if "employee_id" not in session:
        return redirect(url_for("auth.login"))

    mesta = Mesto.query.order_by(
        Mesto.naziv_mesta.asc()
    ).all()

    smestaji = Smestaj.query.all()

    jedinice = SmestajnaJedinica.query.all()

    prevoznici = Prevoznik.query.order_by(
    Prevoznik.id_prevoznika.asc()
    ).all()

    tipovi_prevoznika = PrevoznikTip.query.order_by(
    PrevoznikTip.naziv_tipa_prevoznika.asc()
    ).all()

    prevozi = Prevoz.query.order_by(
        Prevoz.datum_polaska_prevoza.asc()
    ).all()

    izleti = Izleti.query.order_by(
        Izleti.datum_izleta.asc()
    ).all()

    return render_template(
        "employee/catalog.html",
        mesta=mesta,
        smestaji=smestaji,
        jedinice=jedinice,
        prevozi=prevozi,
        izleti=izleti,
        prevoznici=prevoznici,
        tipovi_prevoznika=tipovi_prevoznika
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

    postoji = Mesto.query.filter_by(
        naziv_mesta=naziv_mesta,
        drzava_mesta=drzava_mesta
    ).first()

    if postoji:
        flash("Navedeno  mesto već postoji u katalogu.", "error")
        return redirect(url_for("employee.catalog"))

    novo_mesto = Mesto(
        naziv_mesta=naziv_mesta,
        drzava_mesta=drzava_mesta
    )

    db.session.add(novo_mesto)
    db.session.commit()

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