from flask import Blueprint, render_template, request, redirect, url_for, session
from functools import wraps

from models import Zaposleni
from werkzeug.security import check_password_hash


auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth"
)


# Provera da li je zaposleni prijavljen
def employee_required(view_function):

    @wraps(view_function)
    def decorated_function(*args, **kwargs):

        if "employee_id" not in session:
            return redirect(url_for("auth.login"))

        return view_function(*args, **kwargs)

    return decorated_function


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        lozinka = request.form.get("password", "")

        zaposleni = Zaposleni.query.filter_by(
            email_zaposlenog=email
        ).first()

        if zaposleni is None or not zaposleni.lozinka_hash:
            return render_template(
                "auth/login.html",
                message="Email adresa ili lozinka nisu ispravni."
            ), 401

        if not check_password_hash(zaposleni.lozinka_hash, lozinka):
            return render_template(
                "auth/login.html",
                message="Email adresa ili lozinka nisu ispravni."
            ), 401

        session.clear()

        session["employee_id"] = zaposleni.sifra_zaposlenog
        session["employee_name"] = zaposleni.ime_prezime_zaposlenog

        return redirect(url_for("employee.dashboard"))

    return render_template("auth/login.html")


@auth_bp.route("/logout", methods=["POST"])
def logout():

    session.clear()

    return redirect(url_for("auth.login"))