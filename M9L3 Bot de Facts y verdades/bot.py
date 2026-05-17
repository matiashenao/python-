#IMPORTACIONES
import discord
from discord.ext import commands
import requests
import pyttsx3
from deep_translator import GoogleTranslator
import os
TOKEN = os.getenv("DISCORD_TOKEN")

# Inicializar el motor de texto a voz
engine = pyttsx3.init()
def speak(text):
    engine.say(text)
    engine.runAndWait()
# --- Configuración Mejorada de Voz ---
engine = pyttsx3.init()
engine.setProperty('rate', 150)    # Velocidad más natural
engine.setProperty('volume', 0.9)  # Buen volumen
voices = engine.getProperty('voices')

# Intentar poner voz en español si está disponible
for voice in voices:
    if "spanish" in voice.name.lower():
        engine.setProperty('voice', voice.id)
        break

# Configuración del bot
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)

#Evento de bienvenida y estado del bot
@bot.event
async def on_ready(): #Se usa async porque es un evento que se ejecuta cuando el bot está listo
    print(f"Hemos iniciado sesión como {bot.user}")

@bot.command() #Esto es un decorador que indica que la función es un comando
async def start(ctx):
    await ctx.send(f"Hola, soy tu bot de factoss Comfama. Puedes usar el comando ""$facts"" para tirar un facto aleatorio.")

async def get_facts():
    url = "https://uselessfacts.jsph.pl/random.json?language=en" #El ? indica que lo que sigue son parámetros, en este caso el idioma
    try: #Se usa try porque la solicitud a la API puede fallar por diversas razones, como problemas de conexión o respuestas no válidas. El except captura cualquier error que pueda ocurrir durante la solicitud y maneja la situación de manera adecuada, evitando que el programa se bloquee.
        response = requests.get(url, timeout=10)
        data = response.json()
        print(f"Respuesta de la API de factos: {data}")
        return data.get("text")
    except Exception as e: #Se usa except y no else porque el except captura cualquier error que pueda ocurrir durante la solicitud a la API, como problemas de conexión o respuestas no válidas. El else se ejecutaría solo si no hay errores, pero en este caso queremos manejar cualquier error que pueda surgir.
        print(f"Error en la solicitud: {e}")
        return "No se pudo obtener un facto en este momento. Intentalo más tarde."
#Obtención del facto y respuesta del bot
@bot.command()
async def facto(ctx):
    try:
        
        dato_ingles = await get_facts() #Obtiene el facto en inglés
        print(f"Fact en inglés: {dato_ingles}")
        dato_espanol = GoogleTranslator(source='en', target='es').translate(dato_ingles) #Traduce el facto al español
        print(f"Fact traducido al español: {dato_espanol}")
        await ctx.send(f"Fact: {dato_espanol}") #Envia el facto por mensaje de texto al discord
        speak(dato_espanol) #Vocaliza el facto usando el motor de texto a voz
        await ctx.send(f"Facto: {dato_espanol}") #Envia el facto por mensaje de texto al discord
    except Exception as e:
        print(f"Error en el comando facts: {e}")
        await ctx.send("Ups, algo salió malal procesar el facto.")

bot.run(TOKEN)

#Para ejecutar el bot debemos instalar las dependencias y ejecutar: python3 bot.py

