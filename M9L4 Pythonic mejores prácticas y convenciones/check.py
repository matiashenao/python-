# CÓDIGO CORREGIDO QUE CUMPLE CON LAS REGLAS DE PEP8:
TAX_RATE = 0.2  # Tasa de impuesto


def Tax(Price):
    return Price * TAX_RATE  # Calcula el impuesto a partir del precio


def sum_prices(a, b, c, d):
    """
    Suma los precios proporcionados
    """
    return a + b + c + d


total = sum_prices(100, 200, 300, 400)
tax = Tax(total)
FinalPrice = total + tax
print("El precio final es ", FinalPrice)  # Muestra el precio final
