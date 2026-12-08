from flask import Blueprint, render_template
client_bp=Blueprint("client",__name__)

@client_bp.route("/")
def pocetna():
    return render_template("client/home.html")