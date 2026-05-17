from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuración de la base de datos
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///diary.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# ============================
# MODELOS (a completar en clase)
# ============================

# Aquí falta la clase User
# TODO en clase: crear una tabla con id, login y password
# class User(db.Model):
#     ...
class User(db.Model):
    id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    login = db.Column(db.String(100), unique = True, nullable = False)
    password = db.Column(db.String(100), nullable = False)


# ============================
# RUTAS
# ============================

# INDEX
@app.route("/")
def index():
    return render_template("index.html")

# Ruta de registro
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        login = request.form["login"]
        password = request.form["password"]

        user = User(login=login, password=password)

        db.session.add(user)
        db.session.commit()

        return "Usuario registrado"
    return render_template("register.html")

# Ruta de login
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        form_login = request.form["login"]
        form_password = request.form["password"]
        
        users_db = User.query.all()

        for user in users_db:
            if form_login == user.login and form_password == user.password:
                return redirect("/")
            
        error = "usuario o contraseña incorrectos"
    return render_template("login.html", error=error)

# ============================
# MAIN
# ============================
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
