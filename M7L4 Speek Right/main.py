import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from deep_translator import GoogleTranslator
import random

RATE = 44100 #Las constantes se ponen en mayusucla porque no van a cambiar
SECONDS = 3
MAX_ERRORS = 3

score = 0
errors = 0

words = ["escuela", "gato", "perro", "sol"]
# word_by_level: {
#     "facil": ["gato", "perro", "manzana", "leche", "sol"],
#     "medio": ["banano", "escuela", "amigo", "ventana", "amarillo"],
#     "dificil": ["tecnologia", "universidad", "informacion", "pronunciacion", "imaginacion"
#}
random.shuffle(words)

print("==============================================")
print("        🎤 ¡Bienvenido a SPEEK RIGHT! 🎮")
print("Pronuncia las palabras que apareceren en la pantalla en inglés")
print("==============================================\n")


recognizer = sr.Recognizer()
translator = GoogleTranslator(source="es", target="en")

for word in words:
    print(f"\nPronuncia la palabra: {word}")
    print("Hable ahora...")

    audio_data = sd.rec(
        int(RATE * SECONDS),
        samplerate=RATE,
        channels = 1,
    )

    sd.wait()

    wav.write("output.wav", RATE, audio_data)

    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

            spoken = recognizer.recognize_geoogle(
                audio,
                language="en-US",
            ).lower()

        print(f"Dijiste: {spoken}")

        try:
            correct = translator.translate(word).lower()
            
        except:
            print("Error de traducción, se salta la palabra.")
            continue

        print(f"Respuesta correcta: {correct}")

        if spoken == correct:
            score += 1
            print("Correcto")
        else:
            errors += 1
            print("Incorrecto")
        if errors >= MAX_ERRORS:
            print("Juego terminado por demasiados errores.")
            break

    except:
        errors +=1
        print("No se entendió tu voz")

print(f"Puntaje final: {score}")