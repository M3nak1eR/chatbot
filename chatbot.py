from random import randint

def responderEleccion(eleccion):
    if not eleccion:
        return "Mensaje vacio no valido"

    if eleccion == "1":
        return "Abierto Lun a Vie (Feriado cerrado)"

    elif eleccion == "2":
        return "9hs a 23hs"

    elif eleccion == "3":
        return "Cassete"
