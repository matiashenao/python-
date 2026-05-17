from flask import Flask, render_template, request, url_for

app = Flask(__name__)

# Ruta principal: inicio de la calculadora
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/end')
def end():
    return render_template('end.html')

@app.route("/form")
def form():
    return render_template("form.html")

@app.route("/submit_form", methods=["POST"])
def submit_form():
    name = request.form["name"] #Se pone form es porque de ahí lo estamos sacando
    email = request.form["email"]
    address = request.form["address"]
    date = request.form["date"]

    return render_template("form_result.html", name=name, email=email, address=address, date=date)


if __name__ == '__main__':
    app.run(debug=True)
