#pip3 install sounddevice scipy SpeechRecognition 
#pip3 install googletrans==4.0.0-rc1 --no-warn-scrit-location
#Actulizar librerías depython "python -m pip install --upgrade pip setuptools wheel"

import sounddevice as sd #Sirve para acceder al microfono y grabar audio
import scipy.io.wavfile as wav #Sirve para guardar el audio con  extension .wav
import speech_recognition as sr #Sirve para reconocer el audio y convertirlo en texto
from deep_translator import GoogleTranslator

duration = 5

sample_rate = 44100

recording = sd.rec(
    int(duration * sample_rate),
    samplerate = sample_rate,
    channels = 1,
    dtype = "int16",
)

sd.wait() #Espera a que termine de grabar el audio

wav.write("output.wav", sample_rate, recording)

print("Gración completada, reconociendo...")

recognizer = sr.Recognizer() #Se pone en mayuscula porque es una clase

with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)

    try: #Sirve para manejar los errores
        text = recognizer.recognize_google(audio, language = "es")
        print("Dijiste: ", text)

        lang = input("Ingrese el idioma al que quiere traducir: (es, en, it, fr, pt, ru)")
        translated = GoogleTranslator(source="es", target=lang).translate(text)

        print(f"Traduciendo a, {lang}:", translated)

    except sr.UnknownValueError:
        print("No se reconoció su voz")

    except sr.RequestError as e:
        print(f"Error del servicio {e}")
