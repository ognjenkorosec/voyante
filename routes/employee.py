from flask import Blueprint, render_template, session, redirect, url_for
from models import AgencijskiAranzman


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