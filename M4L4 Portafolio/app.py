from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/contact", methods = ["GET","POST"])
def contact():
    if request.method == True: #Se pone if y no return porque si no no se ejecuta el codigo
        name = request.form["name"]
        message = request.form["message"]
        return f"Gracias {name}, hemos recibido tu mensaje: {message}"
    return render_template("contact.html")

@app.route("/projects")
def projects():
    projects_list = [
        {"name":"Juego Python", "description":"Este juego fue hecho con PyGame", "link":"Link"},
        {"name":"Bot de Discord", "description":"Este Bot fue hecho con Python y. Falsk", "link":"Link"}
    ]

    return render_template("projects.html", projects=projects_list)

if __name__ == "__main__": #Esto sirve para que se ejecute la app, el main significa que se esta ejecutando el archivo directamente
    app.run(debug=True) #debug=True sirve para que se reinicie el servidor cada vez que se guarde un cambio en el codigo