import pyttsx3

# Inicializar el motor

engine = pyttsx3.init()

# Configurar parámetros

engine.setProperty('rate', 150)  # Tasa de habla

engine.setProperty('volume', 0.9)  # Volumen

# Selecciona una voz

voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # 0 - hombre, 1 - mujer (depende del sistema)

# Texto a vocalizar

text = input("\nIntroduce un texto a vocalizar:")


# Vocalizar el texto

engine.say(text)

# Ejecutar la síntesis

engine.runAndWait()