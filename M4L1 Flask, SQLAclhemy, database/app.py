from flask import Flask, request, render_template #El primer Flask es librería y el segundo Flask es la clase o framework
from flask_sqlalchemy import SQLAlchemy

app = Flask("__name__")

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///diary.db" #Vincular archivos de la base de datos con la página web
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Card(db.Model): #Siempre que empieza en mayuscula es una clase
    id = db.Column(db.Integer, primary_key = True) #db significa database, primary key se encarga de asignarle una entrada automatica a las columnas
    title = db.Column(db.String(100), nullable = False) #nullable es para que no puedan dejar el campo vacio o en blanco, Column es columnas
    subtitle = db.Column(db.String(300), nullable = False)
    text = db.Column(db.Text, nullable = False)

    def __repr__(self):
        return f"Card {self.id}" #Esta función nos muestra como se van a ir guardando cada una de las cards (formularios)
@app.route("/", methods=["GET", "POST"]) #Con esto definimos la ruta principal, traen la información de los usuario y la guarda
def index():
    if request.method == "POST":
        title = request.form.get("title") #Con request.form.get traemos la información del formulario
        subtitle = request.form.get("subtitle")
        text = request.form.get("text")

        card = Card(title=title, subtitle=subtitle, text=text)
        db.session.add(card)
        db.session.commit() #Con commit guardamos la información en la base de datos (nuevas entradas)

    cards = Card.query.order_by(Card.id).all() #Con esto traemos todas las entradas de la base de datos y las ordenamos por id

    return render_template("index.html", cards=cards)



if __name__ == "__main__":
    with app.app_context():
        db.create_all() #Crea la base de datos

    app.run(debug=True) #debug true es para que se actualice automaticamente cada vez que hagamos un cambio en el código