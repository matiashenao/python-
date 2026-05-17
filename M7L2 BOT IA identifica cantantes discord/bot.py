import discord
from discord.ext import commands # Importa el módulo commands de discord.ext
import os
import tensorflow as tf #tf es como se importa tensorflow, abreviado como tf
import numpy as np 
from PIL import Image #PIL es la librería de procesamiento de imágenes, Image es un módulo dentro de PIL

#------------------------
if not os.path.exists("images"):
    os.makedirs("images") #Sirve para crear la carpeta images si no existe (exists)

intents = discord.Intents.default() #Los intents son permisos especiales que el bot puede tener
intents.message_content = True #Sirve para permitir que el bot lea el contenido de los mensajes

bot = commands.Bot(command_prefix="!", intents=intents) #Sirve para definir el prefijo del bot y los intents

interpreter = tf.lite.Interpreter(model_path="model.tflite")
interpreter.allocate_tensors()

input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

with open("labels.txt", "r") as f: #r=read f=file
    labels = f.read().splitlines() #splitlines() sirve para dividir el texto en líneas y crear una lista, labels es la lista que contiene las etiquetas

def predict_image(image_path):

    img = Image.open(image_path).convert("RGB")

    img = img.resize((224, 224)) #Redimensiona la imagen a 224x224 píxeles

    img_array = np.array(img, dtype = np.uint8)

    img_array = np.expand_dims(img_array, axis=0)

    interpreter.set_tensor(input_details[0]["index"], img_array)

    interpreter.invoke()

    output = interpreter.get_tensor(output_details[0]["index"])

    result_index = np.argmax(output) #Sirve para guardar el índice de la etiqueta con la mayor probabilidad de que sea una cosa u otra (0, 1, 2...)

    result_index = labels[result_index]

    return result_index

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

        result = predict_image(file_path)

        await ctx.send(f"La imagen es un: {result}")

bot.run("TOKEN") #Reemplaza con tu token de bot real