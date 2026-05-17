import random
import os
import discord
from discord.ext import commands
from bot_logic import gen_pass

intents = discord.Intents.default() #Le da permiso al bot de leer mensajes
intents.message_content = True

bot = commands.Bot(command_prefix = "!", intents=intents) #El simbolo "!" sirve para que cuando mandemos un mensaje se marque que todos los comandos se inician con ese simbolo

@bot.event
async def on_ready():
    print(f"Hemos iniciado sesión como {bot.user}")

@bot.command() #Esto es un decorador que indica que la función es un comando
async def hello(ctx):
    await ctx.send(f"Hola, soy un bot {bot.user}")

@bot.command()
async def pasw(ctx, numero):
    numer = int(numero)
    await ctx.send(gen_pass(numer))

@bot.command()
async def ayuda(ctx):
    ayuda_text = """
    Comandos disponibles:  
    !hello - Saluda al usuario.
    !pasw <número> - Genera una contraseña aleatoria de la longitud especificada.
    !ayuda - Muestra este mensaje de ayuda.
    """
    await ctx.send(ayuda_text)

@bot.command()
async def meme(ctx): #Al usuario poner !meme el bot respondera con un meme random de la carpeta local
    memes_folder = "images"
    memes = ["meme1.jpg", "meme2.jpg", "meme3.jpg"] #Lista de memes disponibles
    selected_meme = random.choice(memes) #Selecciona un meme al azar
    meme_path = os.path.join(memes_folder, selected_meme) #Ruta completa del meme seleccionado
    await ctx.send(file=discord.File(meme_path)) #Envía el meme seleccionado

@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

bot.run("TOKEN")
