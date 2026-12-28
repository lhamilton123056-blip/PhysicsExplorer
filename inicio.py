from flask import Flask, render_template, request,send_from_directory, redirect, url_for, flash, session
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")



@app.route('/bibliografias')
def bibliografias():
    return render_template("bibliografias.html")
@app.route('/conclusiones')
def conclusiones():
    return render_template("conclusiones.html")
@app.route('/e_cinetica')
def e_cinetica():
    return render_template("e_cinetica.html")
@app.route('/e_potencial')
def e_potencial():
    return render_template("e_potencial.html")
@app.route('/fisica')
def fisica():
    return render_template("fisica.html")
@app.route('/friccion')
def friccion():
    return render_template("friccion.html")
@app.route('/potencia')
def potencia():
    return render_template("potencia.html")
@app.route('/sobre_nosotros')
def sobre_nosotros():
    return render_template("sobre_nosotros.html")
@app.route('/trabajo')
def trabajo():
    return render_template("trabajo.html")

# layouts
@app.route('/nav_footer')
def nav_footer():
    return render_template("layouts/nav_footer.html")


if __name__ == "__main__":
    app.run(debug=True)