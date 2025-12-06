def responderEleccion(eleccion):
    if not eleccion:
        return "Mensaje vacio no valido"

    if eleccion == "1":
        return "Abierto Lun a Vie (Feriado cerrado)"

    elif eleccion == "2":
        return "9hs a 23hs"

    elif eleccion == "3":
        return "Cassete: 20.000$, Cd: 25.000$, Vinilo: 50.000$"
    
    elif eleccion == "4":
        return "Rock: pasillo 1, Pop: pasillo 2, Rap 90': pasillo 3, Jazz: pasillo 4, Nacional: pasillo 5"
    
    elif eleccion == "5":
        return "Remeras: 5.000$, Buzos: 7.000$, Pantalones: 7.500$, Camperas: 10.000$"
    
    elif eleccion == "6":
        return "Proximamente, disculpe las molestias"
