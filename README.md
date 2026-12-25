# WoodQuote - Presupuestador para carpinterías

WoodQuote es un programa de terminal que te permite calcular los costos de los materiales, los herrajes y la mano de obra de cada mueble que hacés en tu carpintería.

## Requisitos

- Python 3.8 o superior
- No hace falta instalar ningún paquete: usa solo la librería estándar de Python.

Para ver qué versión tenés instalada:

```bash
python --version
```

## Cómo ejecutarlo

1. Cloná el repositorio (o bajalo como ZIP desde GitHub):

```bash
git clone https://github.com/jpgerez-dev/wood-quote.git
cd wood-quote
```

2. Ejecutá el programa:

```bash
python presupuesto.py
```

Según tu computadora, el comando puede cambiar: en Windows puede ser `python` o `py`, y en Mac o Linux suele ser `python3`. Si uno no funciona, probá con otro.

## Ejemplo de uso

**1) El programa empieza mostrando el listado de materiales y herrajes con sus precios.**

```
=== WoodQuote v0.1 ===

Materiales (precio por m²):
  melamina   $ 9000.00
  mdf        $ 7500.00
  pino       $ 12000.00
  fenolico   $ 10500.00
Herrajes (precio por unidad):
  bisagra    $ 1500.00
  manija     $ 2200.00
  corredera  $ 6800.00
```

**2) Después te pide las piezas.** Por ahora solo se pueden usar los materiales del listado. Si escribís un dato inválido, el programa te avisa y te lo vuelve a pedir.

```
--- Pieza 1 ---
Material: roble
  Esa opción no existe. Opciones: melamina, mdf, pino, fenolico
Material: melamina
Ancho (cm): 220,23
Alto (cm): -5
  Tiene que ser mayor que cero.
Alto (cm): 4
Cantidad: 4.5
  Tenés que escribir un número entero.
Cantidad: 3
¿Agregar otra pieza? (s/n): pimo
  Respondé s o n.
¿Agregar otra pieza? (s/n): s

--- Pieza 2 ---
Material: pino
Ancho (cm): 240
Alto (cm): 100
Cantidad: 2
```

**3) Después de cada pieza, te pregunta si querés agregar otra.** Podés responder sí o no.

```
¿Agregar otra pieza? (s/n): no
```

**4) Igual que con las piezas, podés cargar herrajes o no.** Para terminar, apretá Enter sin escribir nada.

```
Herraje (Enter para terminar): no
  Esa opción no existe. Opciones: bisagra, manija, corredera
Herraje (Enter para terminar): bisagra
Cantidad: 3
Herraje (Enter para terminar):
```

**5) Después de cargar las piezas y los herrajes, te muestra el resumen del presupuesto.**

```
=== Resumen ===
3 x melamina 220.23 x 4 cm       0.26 m²    $ 2378.48
2 x pino 240 x 100 cm            4.80 m²    $ 57600.00
3 x bisagra                                 $ 4500.00

Materiales:          $ 59978.48
Herrajes:            $ 4500.00
Mano de obra (30 %): $ 19343.55
TOTAL:               $ 83822.03
Pieza más cara: pino 240 x 100 cm
```

**6) Por último, te pregunta si querés armar otro presupuesto.** Podés responder sí o no.

```
¿Armar otro presupuesto? (s/n): no
¡Gracias por usar WoodQuote!
```

## Próxima versión

- Agregar materiales y herrajes nuevos mientras se usa el programa, indicando su precio.
- Guardar cada presupuesto en un archivo de texto.
- Mostrar el detalle ordenado de la pieza más cara a la más barata.
- Aplicar un descuento por pago en efectivo, con un porcentaje que elige el usuario.
