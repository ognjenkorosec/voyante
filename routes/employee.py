from flask import Blueprint, render_template

from routes.auth import employee_required


employee_bp = Blueprint(
    "employee",
    __name__,
    url_prefix="/employee"
)


@employee_bp.route("/")
@employee_required
def dashboard():
    return render_template("employee/dashboard.html")