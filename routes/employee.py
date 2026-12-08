from flask import Blueprint, render_template, session, redirect, url_for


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