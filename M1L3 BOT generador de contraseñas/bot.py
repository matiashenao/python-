import discord
import random

def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>"
    password = ""

    for i in range(pass_length):
        password += random.choice(elements)

    return password

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Hemos iniciado sesión como {client.user}")

@client.event
async def on_message(message):
    if  message.author == client.user:
        return
    if message.content.startswith("hola"):
        await message.channel.send("HOLA!")
    elif message.content.startswith("pass"):
        await message.channel.send("Tu contraseña es " + gen_pass(10))
client.run("TOKEN") #PIN/TOKEN del bot

client.run("TOKEN")