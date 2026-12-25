"""WoodQuote v0.1: presupuestos de carpintería desde la terminal.
 
Se ejecuta con: python presupuesto.py
"""
 
import calculos
import precios
 
 
def mostrar_precios():
    """Muestra los materiales y los herrajes con sus precios. No devuelve nada."""
    print("Materiales (precio por m²):")
    for material, precio in precios.precio_materiales.items():
        print(f"  {material:<10} $ {precio:.2f}")
 
    print("Herrajes (precio por unidad):")
    for herraje, precio in precios.precio_herrajes.items():
        print(f"  {herraje:<10} $ {precio:.2f}")
 
 
def pedir_numero(mensaje, tipo=float):
    """Pide un número mayor que cero hasta que el usuario escriba uno válido.
 
    Recibe el texto de la pregunta y el tipo de número: float (medidas)
    o int (cantidades). Devuelve el número ya convertido.
    """
    while True:
        texto = input(mensaje).strip().replace(",", ".")
 
        # Validación 1: ¿es un número?
        try:
            numero = tipo(texto)
        except ValueError:
            if tipo == int:
                print("  Tenés que escribir un número entero.")
            else:
                print("  Tenés que escribir un número.")
            continue
 
        # Validación 2: ¿es mayor que cero?
        if numero <= 0:
            print("  Tiene que ser mayor que cero.")
            continue #continue hace que vuelva al principio del while, no ejecuta lo que sigue
 
        return numero
 
 
def pedir_opcion(mensaje, opciones, permitir_vacio=False):
    """Pide un nombre que exista en un diccionario de precios.
 
    Recibe el texto de la pregunta, el diccionario de opciones y si se
    permite dejar la respuesta vacía (para terminar una carga).
    Devuelve el nombre en minúsculas, o "" si quedó vacío y está permitido.
    """
    while True:
       texto = input(mensaje).strip().lower() #strip() quita espacios al principio y al final, lower() pasa a minúsculas
 
        if texto == "" and permitir_vacio:
            return ""
 
        if texto in opciones:
            return texto
 
        print(f"  Esa opción no existe. Opciones: {', '.join(opciones)}") #f significa que es un f-string, join() une los elementos de la lista con el separador que le pongamos, en este caso una coma y un espacio.
 
 
def preguntar_si_no(mensaje):
    """Hace una pregunta de sí o no.
 
    Recibe el texto de la pregunta. Devuelve True si la respuesta es sí
    y False si es no. Vuelve a preguntar si la respuesta no es válida.
    """
    while True:
        respuesta = input(mensaje).strip().lower()
 
        if respuesta in ("s", "si", "sí"):
            return True
        if respuesta in ("n", "no"):
            return False
 
        print("  Respondé s o n.")
 
 
def cargar_piezas():
    """Pide las piezas una por una y calcula la superficie y el costo de cada una.
 
    No recibe nada. Devuelve una lista de diccionarios, uno por pieza.
    """
    piezas = []
 
    while True:
        print(f"\n--- Pieza {len(piezas) + 1} ---")
        material = pedir_opcion("Material: ", precios.precio_materiales)
        ancho = pedir_numero("Ancho (cm): ")
        alto = pedir_numero("Alto (cm): ")
        cantidad = pedir_numero("Cantidad: ", int)
 
        superficie = calculos.calcular_superficie(ancho, alto, cantidad)
        costo = calculos.calcular_costo(superficie, precios.precio_materiales[material])
 
        pieza = {
            "material": material,
            "ancho": ancho,
            "alto": alto,
            "cantidad": cantidad,
            "superficie": superficie,
            "costo": costo,
        }
        piezas.append(pieza)
 
        if not preguntar_si_no("¿Agregar otra pieza? (s/n): "):
            break
 
    return piezas
 
 
def cargar_herrajes():
    """Pide los herrajes hasta que el usuario deje el nombre vacío.
 
    No recibe nada. Devuelve una lista de diccionarios, uno por herraje
    (puede estar vacía si no se cargó ninguno).
    """
    herrajes = []
    print()
 
    while True:
        nombre = pedir_opcion("Herraje (Enter para terminar): ",
                              precios.precio_herrajes, permitir_vacio=True)
        if nombre == "":
            break
 
        cantidad = pedir_numero("Cantidad: ", int)
        costo = calculos.calcular_costo(cantidad, precios.precio_herrajes[nombre])
 
        herrajes.append({"nombre": nombre, "cantidad": cantidad, "costo": costo})
 
    return herrajes
 
 
def describir_pieza(pieza):
    """Arma el texto de una pieza, por ejemplo "melamina 60 x 200 cm".
 
    Recibe el diccionario de la pieza. Devuelve el texto.
    """
    return f"{pieza['material']} {pieza['ancho']:g} x {pieza['alto']:g} cm"
 
 
def mostrar_resumen(piezas, herrajes, porcentaje_mano_de_obra=30):
    """Calcula los totales y muestra el resumen del presupuesto.
 
    Recibe la lista de piezas, la lista de herrajes y el porcentaje
    de mano de obra (30 si no se indica otro). No devuelve nada.
    """
    subtotal_materiales = calculos.calcular_subtotal(piezas)
    subtotal_herrajes = calculos.calcular_subtotal(herrajes)
    mano_de_obra = calculos.calcular_mano_de_obra(
        subtotal_materiales + subtotal_herrajes, porcentaje_mano_de_obra)
    total = subtotal_materiales + subtotal_herrajes + mano_de_obra
    pieza_mas_cara = calculos.buscar_pieza_mas_cara(piezas)
 
    print("\n=== Resumen ===")
    for pieza in piezas:
        descripcion = f"{pieza['cantidad']} x {describir_pieza(pieza)}"
        print(f"{descripcion:<30} {pieza['superficie']:>6.2f} m²    $ {pieza['costo']:.2f}")
 
    for herraje in herrajes:
        descripcion = f"{herraje['cantidad']} x {herraje['nombre']}"
        print(f"{descripcion:<30} {'':>13}$ {herraje['costo']:.2f}")
 
    etiqueta_mano_de_obra = f"Mano de obra ({porcentaje_mano_de_obra} %):"
    print()
    print(f"{'Materiales:':<21}$ {subtotal_materiales:.2f}")
    print(f"{'Herrajes:':<21}$ {subtotal_herrajes:.2f}")
    print(f"{etiqueta_mano_de_obra:<21}$ {mano_de_obra:.2f}")
    print(f"{'TOTAL:':<21}$ {total:.2f}")
    print(f"Pieza más cara: {describir_pieza(pieza_mas_cara)}")
 
 
def armar_presupuesto():
    """Arma un presupuesto completo: precios, piezas, herrajes y resumen.
 
    No recibe ni devuelve nada.
    """
    mostrar_precios()
    piezas = cargar_piezas()
    herrajes = cargar_herrajes()
    mostrar_resumen(piezas, herrajes)
 
 
def main():
    """Arranca el programa y repite presupuestos hasta que el usuario diga que no."""
    print("=== WoodQuote v0.1 ===\n")
 
    while True:
        armar_presupuesto()
        print() # print() hace un salto de línea para separar presupuestos
        if not preguntar_si_no("¿Armar otro presupuesto? (s/n): "): #not es negación, invierte True y False
            break
        print()
 
    print("¡Gracias por usar WoodQuote!")
 
 
if __name__ == "__main__":
    main()