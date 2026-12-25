"""Funciones que hacen las cuentas del presupuesto."""


def calcular_superficie(ancho_cm, alto_cm, cantidad):
    """Calcula la superficie total de una pieza en m².

    Recibe el ancho y el alto en centímetros y la cantidad de piezas iguales.
    Devuelve los m² de una pieza multiplicados por la cantidad.
    Lanza ValueError si alguna medida o la cantidad no es mayor que cero.
    """
    if ancho_cm <= 0 or alto_cm <= 0 or cantidad <= 0:
        raise ValueError("Las medidas y la cantidad tienen que ser mayores que cero.")

    return (ancho_cm / 100) * (alto_cm / 100) * cantidad


def calcular_costo(cantidad, precio_unitario):
    """Calcula un costo.

    Recibe una cantidad (m² en las piezas, unidades en los herrajes)
    y el precio de cada una. Devuelve la cantidad por el precio.
    """
    return cantidad * precio_unitario


def calcular_subtotal(items):
    """Suma los costos de una lista de piezas o de herrajes.

    Recibe una lista de diccionarios que tienen la clave "costo".
    Devuelve la suma de todos los costos (0 si la lista está vacía).
    """
    subtotal = 0
    for item in items:
        subtotal = subtotal + item["costo"]
    return subtotal


def calcular_mano_de_obra(base, porcentaje):
    """Calcula la mano de obra como un porcentaje de la base.

    Recibe la base (materiales + herrajes) y el porcentaje (por ejemplo, 30).
    Devuelve el importe de la mano de obra.
    Lanza ValueError si el porcentaje es negativo.
    """
    if porcentaje < 0:
        raise ValueError("El porcentaje de mano de obra no puede ser negativo.")

    return base * porcentaje / 100


def buscar_pieza_mas_cara(piezas):
    """Busca la pieza con el costo más alto.

    Recibe la lista de piezas (cada una es un diccionario con la clave "costo").
    Devuelve el diccionario de la pieza más cara.
    """
    pieza_mas_cara = piezas[0]
    for pieza in piezas:
        if pieza["costo"] > pieza_mas_cara["costo"]:
            pieza_mas_cara = pieza
    return pieza_mas_cara