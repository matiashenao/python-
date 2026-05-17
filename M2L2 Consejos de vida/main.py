import discord
from discord.ext import commands #Importa la librería de comandos de discord.py
import random
from dotenv import load_dotenv #Esto nos sevirá para ocultar el token del bot
import os #Importa la librería para manejar variables de entorno, viene con python

load_dotenv() #Carga las variables de entorno desde el archivo .env
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default() #Esto sirve para definir los permisos del bot de leer mensajes
bot = commands.Bot(command_prefix="!", intents=intents) #Define el prefijo para los comandos del bot (!)

@bot.event #Evento que se activa cuando el bot está listo
async def on_ready(): #Evento que se activa cuando el bot está listo
    print(f'Bot conectado como {bot.user}') #Imprime en la consola que el bot está conectado

consejos = [
        "No dejes para mañana lo que puedas hacer hoy.",
        "La práctica hace al maestro.",
        "El conocimiento es poder.",
        "Sé amable con los demás.",
        "Nunca es tarde para aprender algo nuevo."
    ]

objetos = {
        "botella": "🥤Una botella de plástico tarda hasta **450 años** en desaparecer. ¡Increíble, ¿no?! 😱",
        "chicle": "🍬Un chicle puede tardar hasta **5 años** en descomponerse si lo tiras al suelo. ¡Mejor tíralo a la basura! 🚮",
        "lata": "🥫Una lata de aluminio puede tardar hasta **200 años** en desaparecer. ¡No la tires al suelo! 🚮",
        "papel": "📄El papel tarda entre **2 y 6 semanas** en descomponerse. ¡Recicla siempre que puedas! ♻️",
        "vidrio": "🍾El vidrio puede tardar hasta **1 millón de años** en desaparecer. ¡No lo tires al suelo! 🚮",
        "colilla": "🚬Una colilla de cigarrillo puede tardar hasta **10 años** en descomponerse. ¡No la tires al suelo! 🚮",
        "pañal": "🧷Un pañal desechable puede tardar hasta **500 años** en desaparecer. ¡Usa pañales reutilizables! 🌿",
    }


@bot.command()
async def consejo(ctx): 
    await ctx.send(random.choice(consejos)) #Envía un consejo aleatorio al canal donde se ejecutó el comando

@bot.command()
async def tiempo_descomposicion(ctx, *, objeto: str):
    objeto = objeto.lower() #Convierte el nombre del objeto a minúsculas para evitar problemas de mayúsculas/minúsculas
    if objeto in objetos:
        await ctx.send(objetos[objeto]) #Envía el tiempo de descomposición del objeto si está en la lista
    else:
        await ctx.send("Lo siento, no tengo información sobre ese objeto. 😔") #Mensaje si el objeto no está en la lista


bot.run(TOKEN)