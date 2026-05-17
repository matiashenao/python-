#IMPORTACIONES
import discord
from discord.ext import commands
import requests
import pyttsx3
import aiohttp
import asyncio
import os
TOKEN = os.getenv("TOKEN_OPENWEATHERMAP") #Obtenemos el token de la API de OpenWeatherMap desde las variables de entorno
API_KEY = os.getenv("API_KEY") #Obtenemos la API KEY desde las variables de entorno
API_KEY_DISCORD = os.getenv("DISCORD_TOKEN") #Obtenemos el token del bot de Discord desde las variables de entorno
#La API KEY es de OpenWeatherMap, puedes obtener una gratis registrándote en su sitio web. Es necesaria para hacer las solicitudes de clima.

# Inicializar el motor de texto a voz
engine = pyttsx3.init()

# Configuración del bot
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)

#Evento de bienvenida
"""
def get_weather(city: str) -> str: #Funcion para obtener el clima de una ciudad usando wttr.in
    base_url = f"https://wttr.in/{city}?format=%C+%t" #Formato: "Condicion + Temperatura"
    response = requests.get(base_url, timeout=10, headers={"User-Agent":"weatherbot"}) #Tiempo de espera para la respuesta
    if response.status_code == 200:
        return response.text.strip()
    else:
        return "No se pudo obtener la info del clima :c"
"""

#Posible alternativa a request
async def get_weather(city: str) -> str:
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=es"

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            if response.status == 200:
                data = await response.json()

                temp = data["main"]["temp"]
                desc = data["weather"][0]["description"]

                return f"{desc}, {temp}°C"
            else:
                return "Ciudad no encontrada o error en la API."


#Comando para obtener el clima
def speak(text: str):
    engine.say(text) #Vocaliza el texto
    engine.runAndWait() #Espera a que termine de hablar antes de continuar con el programa


#Posible alternativa a request
@bot.command()
async def weather(ctx, city: str):
    weather_info = await get_weather(city)
    await ctx.send(f"Clima en {city}: {weather_info}")
    speak(weather_info)
""""
#Comando para obtener el clima
@bot.command()
async def weather(ctx, *, city: str): #Definimos ciudad en la variable weather
    weather_info = get_weather(city)
    print(weather_info)
    await ctx.send(f"El clima en {city} es: {weather_info}")
    speak(weather_info)
"""
bot.run(API_KEY_DISCORD)