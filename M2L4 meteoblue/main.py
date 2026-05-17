from flask import Flask
import random

app = Flask(__name__) # Crear una instancia de la aplicación Flask

facts_list = [
"Más del 50% de los jóvenes entre 18 y 34 años se consideran dependientes del smartphone.",
"Las redes sociales tienen cosas buenas y malas, ¡hay que usarlas con conciencia!",
"El estudio de la adicción tecnológica es un tema muy actual en la ciencia."
]
@app.route("/") # Decorador que define la ruta principal de la aplicación
def hello(): #Esto lo que hace es definir una ruta para la aplicación web
    return "<h1>Bienvenidos a mi pagina web</h1> <a href=' /random_facts'>Ver un hecho al azar</a>"



@app.route("/random_facts") # Ruta para mostrar los datos random.
def random_facts():
    return f"<h1>{random.choice(facts_list)}</h1>" # Retorna un hecho aleatorio de la lista en formato HTML

@app.route("/generador") # Ruta para mostrar ventana de generador de contraseñas.
def generador():
    elementos = "+-/*!&$#?=@<＞abcdefghijklnopqrstuvwxyZABCDEFGHIJKLMNOPORSTUVWXYZ1234567890"

    longitud = int(input("¿Cuántos careacteres quieres que tenga tu contraseña?: "))

    contrasena = ""

    for i in range(longitud):
        contrasena += random.choice(elementos)


    print(f"Tu contraseña es: {contrasena}")
    
if __name__ == "__main__":
    app.run(debug=True) # Esto permite que Flask se ejecute en modo de depuración