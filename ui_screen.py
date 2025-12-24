from os import system
import maps_events
import sound_events

logo = """
▓██   ██▓ ▒█████   █    ██  ██▀███       ▄████  ▄▄▄       ███▄ ▄███▓▓█████ 
 ▒██  ██▒▒██▒  ██▒ ██  ▓██▒▓██ ▒ ██▒    ██▒ ▀█▒▒████▄    ▓██▒▀█▀ ██▒▓█   ▀ 
  ▒██ ██░▒██░  ██▒▓██  ▒██░▓██ ░▄█ ▒   ▒██░▄▄▄░▒██  ▀█▄  ▓██    ▓██░▒███   
  ░ ▐██▓░▒██   ██░▓▓█  ░██░▒██▀▀█▄     ░▓█  ██▓░██▄▄▄▄██ ▒██    ▒██ ▒▓█  ▄ 
  ░ ██▒▓░░ ████▓▒░▒▒█████▓ ░██▓ ▒██▒   ░▒▓███▀▒ ▓█   ▓██▒▒██▒   ░██▒░▒████▒
   ██▒▒▒ ░ ▒░▒░▒░ ░▒▓▒ ▒ ▒ ░ ▒▓ ░▒▓░    ░▒   ▒  ▒▒   ▓▒█░░ ▒░   ░  ░░░ ▒░ ░
 ▓██ ░▒░   ░ ▒ ▒░ ░░▒░ ░ ░   ░▒ ░ ▒░     ░   ░   ▒   ▒▒ ░░  ░      ░ ░ ░  ░
 ▒ ▒ ░░  ░ ░ ░ ▒   ░░░ ░ ░   ░░   ░    ░ ░   ░   ░   ▒   ░      ░      ░   
 ░ ░         ░ ░     ░        ░              ░       ░  ░       ░      ░  ░
 ░ ░                                                                       
"""

def nueva_partida() -> dict:
    """
    Funcion genera y remplaza el personaje por defecto
    de los mapas, dejandolo compatible con la personalizacion
    del jugador.
    
    :return: Retorna un diccionario con la informacion
    necesaria para crear al personaje en el juego.
    :rtype: dict
    """
    header = "╔══════════════════════════════════════╗\n" \
             "║            NUEVA PARTIDA             ║\n" \
             "╚══════════════════════════════════════╝"
    
    system("cls")
    
    print(logo)
    print(header)
    
    nombre_jugador = input(" ⛧ | Ingresa tu nombre: ")
    personaje_jugador = input(" ⛧ | Selecciona tu personaje: ").lower()

    personaje = {
        "nombre": nombre_jugador,
        "personaje": personaje_jugador,
    }

    if personaje_jugador != "x":

        new_maps = []
        for map in maps_events.maps_tiles:
            new_maps.append(map.replace("x", personaje["personaje"]))
        
        maps_events.maps_tiles = new_maps

    return personaje

def salir():
    exit(0)

opciones_principales = {
    "nueva_partida": {
        "display": "Nueva Partida",
        "descripcion": "Creas una nueva partida empezando de 0.",
        "accion": nueva_partida
    },
    "continuar": {
        "display": "Continuar",
        "descripcion": "Continua tu partida donde la dejaste.",
        "accion": ""
    },
    "salir": {
        "display": "Salir del Juego",
        "descripcion": "Decides terminar tu experiencia aqui, para tenerla en la vida real.",
        "accion": salir
    }
}

def __renderizar__menu__():
    contador = 0
    display_options = []

    # Encabezado del menú
    header = "╔══════════════════════════════════════╗\n" \
             "║           MENÚ PRINCIPAL             ║\n" \
             "╚══════════════════════════════════════╝"
    display_options.append(header)

    # Opciones
    for key, value in opciones_principales.items():
        num_sel = f"{contador:02}"  # siempre dos dígitos
        option_line = f" {num_sel} │ {value['display']} → {value['descripcion']}"
        display_options.append(option_line)
        contador += 1

    # Pie del menú
    footer = "════════════════════════════════════════"
    display_options.append(footer)

    menu = "\n".join(display_options)
    return [menu, 0, contador]


def menu_principal() -> dict:
    sound_events.escuchar("menu")
    while True:

        system("cls")
        print(logo)

        opciones, opcion_minima, opcion_maxima = __renderizar__menu__()
        print(opciones)


        try:
            opcion = int(input("¿Que haras? Selecciona un numero => "))
        except:
            continue

        if opcion >= opcion_minima and opcion <= opcion_maxima:
            break
    
    opcion_key = list(opciones_principales.keys())[opcion]
    resultado_opcion = opciones_principales[opcion_key]["accion"]()

    return resultado_opcion