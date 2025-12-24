from os import system
from time import sleep
import sound_events, animations

maps_tiles = [
"""
===============###===============
=                              x|
=                               =
============                    =
=          =                    =
=   0=     =                    =
=                               =
=================================
""",

"""
========================================================================================
=                                                                                      =
===#===                                                                                =
=     |x                                                                               =
=     =                                www  ww www                                     =
=======                          wwwwww   www                                          =
=                                      www                                             |
=                                                                                      =
========================================================================================
""",

"""
===============__===============
=               x              =
=                              =
=                              =
=                              =
=                              =
================================
"""

]

maps = {
    0: {
        "ambiente": "lluvia_casa",
        "pasos": "pasos_casa" 
    },
    1: {
        "ambiente": "lluvia_patio",
        "pasos": "pasos_patio"
    },
    2: {
        "ambiente": "lluvia_casa",
        "pasos": "pasos_casa"
    }
}



def mostrar_texto(dialogo: str, sonido: str = None):
    
    sound_events.escuchar_fx(sonido)

    len_dialogo = len(dialogo)
    barra_superior = "═" * len_dialogo
    
    arriba = "╔" + barra_superior + "╗"
    mensaje = "║" + dialogo + "║"
    abajo = "╚" + barra_superior + "╝"

    print(arriba + "\n" + mensaje + "\n" + abajo)

def scream(file_scream: str, sonido_scream: str = None):

    system("cmd.exe /c type screams/sunrise.cs")

def puerta(index_map_ir: int, sonido_nombre: str = "puerta") -> list:
    
    sound_events.escuchar_fx(sonido_nombre)    
    animations.mostrar_animacion("puerta", 0.3)

    #return ["nivel", index_map_ir, maps[index_map_ir]]
    return ["nivel", index_map_ir, retornar_mapa(index_map_ir)]

def retornar_mapa(index_mapa: int):

    try:
        sound_events.detener()
    except:
        pass
    
    mapa_info = maps[index_mapa]
    ambiente = mapa_info["ambiente"]

    sound_events.escuchar(ambiente)
    ######### CREAR OPCION DE QUE A LA HORA DE CRUZAR UNA PUERTA EL JUGADOR QUEDE DEL OTRO LADO DE LA PUERTA.
    # DEJANDOLE LA RESPONSABILIDAD A LA PUERTA DE CRUZAR AL JUGADOR
    return maps_tiles[index_mapa]

def lento(ms_low: float):
    sleep(ms_low)

events_maps = {

    0: {
        "=": {
            "tipo": ["block"]
        },
        "0": {
            "tipo": ["text"],
            "eventos": {
                "uno": [mostrar_texto, ["Como quisiera dormir. Se nota que esta lluvia no acabara pronto.", "dormir"]]
            }
        },
        "#": {
            "tipo": ["text"],
            "eventos": {
                "uno": [mostrar_texto, ["Afuera esta obscuro, no logro ver nada.", "rayo"]]
            }
        },
        "|": {
            "tipo": ["puerta"],
            "eventos": {
                "uno": [puerta, [1]]
            }
        }
    },
    1: {
        "|": {
            "tipo": ["puerta"],
            "eventos": {
                274: [puerta, [0]],
                622: [puerta, [2]]
            }
        },
        "=": {
            "tipo": ["block"]
        },
        "#": {
            "tipo": ["text"],
            "eventos": {
                "uno": [mostrar_texto, ["Como quisiera dormir. Se nota que esta lluvia no acabara pronto.", "dormir"]],
            }
        },
        "w": {
            "tipo": ["historial", "traspasable"],
            "eventos": {
                "uno": [lento, [0.05]]
            }
        }
    },
    2: {
        "=": {
            "tipo": ["block"]
        },
        "_": {
            "tipo": ["puerta"],
            "eventos": {
                "uno": [puerta, [1]]
            }
        }
    }
}

events_maps_old = {

    0: {
        "=": ["block", "no_historial"],
        "0": [mostrar_texto, ["Como quisiera dormir. Se nota que esta lluvia no acabara pronto.", "dormir"], "text", "no_historial"],
        "#": [mostrar_texto, ["Afuera esta obscuro, no logro ver nada.", "rayo"], "text", "no_historial"],
        "|": [puerta, [1], "no_historial"]
    },
    1: {
        "=": ["block", "no_historial"],
        "|": [puerta, [0], "no_historial"],
        "#": [mostrar_texto, ["Esta es mi casa, desde aqui se ve tan acogedora.", "rayo"], "text", "no_historial"],
        "w": [lento, [0.02]]
    }
}
def __obtener__eventos__(obstaculo: dict, index_obstaculo: int) -> list:

    # Obtiene la lista de eventos 
    evento = obstaculo["eventos"]

    # Si la lista de eventos contiene solo un evento de ese tipo en el mapa, lo retorna
    lista_eventos = list(evento.keys())
    if 1 == len(lista_eventos):

        return evento[lista_eventos[0]]
    
    # Retorna el evento asociado al index del caracter
    return evento.get(index_obstaculo)

def es_traspasable(nivel_actual: int, char_verificar: str) -> bool:
    """
    eventos_nivel_char = maps_events.events_maps.get(self.nivel_actual)
    evento_asociado_char = eventos_nivel_char.get(char_obst)
    if evento_asociado_char:

        if "no_historial" in evento_asociado_char:
            return " """
        
    eventos_nivel = events_maps.get(nivel_actual)
    existe_char = eventos_nivel.get(char_verificar)
    
    if existe_char:

        atributos = existe_char.get("tipo")
        if "historial" not in atributos:
            return False


    return True


def procesar_evento(mapa_actual: str, nivel_actual: int, caracter_obstaculo: str, index_obstaculo: int):
    
    # Se obtiene el objeto de los eventos donde viene tipo del evento (list) y los eventos (dict) el cual
    # contiene los indices de los eventos asociados donde estan asociados en el mapa. 
    obstaculo = events_maps[nivel_actual].get(caracter_obstaculo)

    if not obstaculo:
        return None

    tipo_obstaculo = obstaculo["tipo"]

    if "block" in tipo_obstaculo:
        return ["map", mapa_actual]

    evento = __obtener__eventos__(obstaculo, index_obstaculo)
    if not evento:
        print("ERROR: NO HAY EVENTO ASOCIADO A el caracter", caracter_obstaculo,"con el index", index_obstaculo)
        exit(0)
        return None
    # Se ejecuta la funcion que muestra el texto y retorna el mismo mapa
    if "text" in tipo_obstaculo:
        evento[0](*evento[1])
        return ["map", mapa_actual]

    # En caso de ser una funcion namas se ejecuta con sus parametros
    elif callable(evento[0]) == True:
        return evento[0](*evento[1])

def procesar_evento_antiguo(mapa_actual: str, nivel_actual: int, caracter_obstaculo: str, index_obstaculo: int):

    obstaculo = events_maps[nivel_actual].get(caracter_obstaculo)

    if not obstaculo:
        return None

    if "block" in obstaculo:
        return ["map", mapa_actual]

    elif "text" in obstaculo:
        obstaculo[0](*obstaculo[1])
        return ["map", mapa_actual]

    elif puerta in obstaculo:
        return obstaculo[0](*obstaculo[0])

    elif callable(obstaculo[0]) == True:
        return obstaculo[0](*obstaculo[1])
    




