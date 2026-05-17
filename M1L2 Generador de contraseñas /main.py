import random

elementos = "+-/*!&$#?=@<＞abcdefghijklnopqrstuvwxyZABCDEFGHIJKLMNOPORSTUVWXYZ1234567890"

longitud = int(input("¿Cuántos careacteres quieres que tenga tu contraseña?: "))

contrasena = ""

for i in range(longitud):
    contrasena += random.choice(elementos)


print(f"Tu contraseña es: {contrasena}")