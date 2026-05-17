import discord
from discord.ext import commands # Importa el módulo commands de discord.ext
import os

if not os.path.exists("images"):
    os.makedirs("images") #Sirve para crear la carpeta images si no existe

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event #Sirve para ver si el bot está listo y conectado
async def on_ready():
    print(f'Bot conectado como {bot.user}')

@bot.command()
async def check(ctx): #Sirve para comprobar si el bot está en línea
    if not ctx.message.attachments:
        await ctx.send("No hay un archivo adjunto.")
        return

    for attachment in ctx.message.attachments:
        file_path = os.path.join("images", attachment.filename)

        await attachment.save(file_path)

        await ctx.send(f"Imagen guardada como: {attachment.filename}")

bot.run("TOKEN") #Reemplaza con tu token de bot real