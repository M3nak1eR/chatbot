from chatbot import *

mensajeGenerico = """
elija que desea saber:
1. Dias de apertura
2. Horarios de apertura
3. Precio de venta
4. Estanteria
5. Tienda de ropa
6. consultas
7. salir
"""


eleccion = input(mensajeGenerico)


while eleccion != "7":

    print(responderEleccion(eleccion))

    eleccion = input(mensajeGenerico)