from flask import Flask, render_template, url_for

app= Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/saludo.html/<nombres>")
def saludo(nombre):
    return render_template("saludo.html", persona=nombre)

@app.route("/menu")
def menu():
    return render_template("menu.html")

@app.route("/energia/<opcion>")
def energia(opcion):
    if opcion == "pequena":
        consumo = "Bajo consumo de energía"
    elif opcion == "mediana":
        consumo = "Consumo moderado de energía"
    elif opcion == "grande":
        consumo = "Alto consumo de energía"


    return render_template("resultado.html", consumo=consumo) 

if __name__ == "__main__":
    app.run(debug=True)

