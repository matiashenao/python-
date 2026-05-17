import random # Para seleccionar chistes y datos curiosos de forma aleatoria
import pyttsx3  # Para la síntesis de voz


def configurar_motor(velocidad=150, volumen=0.9, voz_id=0):
    """
    Configura el motor de síntesis de voz con los parámetros proporcionados.
    """
    engine = pyttsx3.init()
    engine.setProperty('rate', velocidad)
    engine.setProperty('volume', volumen)
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[voz_id].id)
    return engine # Devuelve el motor configurado para ser utilizado posteriormente en la vocalización de texto


def vocalizar_texto(engine, texto):
    """
    Vocaliza el texto proporcionado utilizando el motor configurado.
    """
    print(f"\n💬 {texto}")
    engine.say(texto) # Agrega el texto al caché para ser vocalizado
    engine.runAndWait() # Ejecutar el texto anterior y después de ejecutarlo lo borra del caché para a posterior poder ejecutar otro. (Ejecuta la síntesis de voz)


def main():
    print("🎙️ Bienvenido al programa de síntesis de voz")
    print("¿Qué deseas escuchar?")
    print("1. Un chiste de Python 😂")
    print("2. Un dato curioso 🧠")
    print("3. Escribir mi propio texto ✍️")

    opcion = input("Selecciona una opción (1-3): ").strip()

    # Configuración del motor de voz
    velocidad = int(input("Introduce la velocidad de habla (por defecto 150): ") or 150)
    volumen = float(input("Introduce el volumen (por defecto 0.9): ") or 0.9)
    voz_id = int(input("Selecciona la voz (0: inglés, 1: español): ") or 0)

    engine = configurar_motor(velocidad, volumen, voz_id)

    chistes = [
        "¿Qué hace una variable cuando se aburre? Se cambia sola.",
        "¿Por qué el bucle while rompió con el for? Porque ya no encontraba la condición adecuada.",
        "Había una vez un bucle infinito... y sigue ahí.",
        "Le dije a mi string que no gritara, pero estaba en mayúsculas."
    ]

    datos_curiosos = [
        "Python fue creado por Guido van Rossum y su nombre viene de Monty Python.",
        "Python es uno de los lenguajes más usados en inteligencia artificial.",
        "Grandes empresas como Google y Netflix usan Python."
    ]

    if opcion == '1':
        texto = random.choice(chistes)
        vocalizar_texto(engine, texto)

    elif opcion == '2':
        texto = random.choice(datos_curiosos)
        vocalizar_texto(engine, texto)

    elif opcion == '3':
        texto = input("📝 Escribe el texto que deseas vocalizar:\n> ").strip()
        if texto:
            vocalizar_texto(engine, texto)
        else:
            print("❌ No ingresaste ningún texto.")

    else:
        print("❌ Opción no válida. Ejecuta el programa nuevamente.")


if __name__ == "__main__": #Esto sirve para que el programa se ejecute solo si se ejecuta directamente, no si se importa como módulo
    main()