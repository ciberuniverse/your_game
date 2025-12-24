from pynput import keyboard
from os import system
import time
import maps_events, ui_screen, sound_events

class Personaje():

    def __init__(self, nombre, nivel_actual: int = 0, personaje: str = "x"):

        self.nombre = nombre
        self.nivel_actual = nivel_actual
        self.personaje = personaje

        self.historial_char = " "

        #### Seccion de pasos
        self.cooldown_sonido = 2.5
        self.ultimo_sonido = 0
        self.sonido_paso = "pasos_casa"
    
    def __pasos__(self):

        ahora = time.time()
        if self.cooldown_sonido <= ahora - self.ultimo_sonido:

            self.pasos_sonido = 0
            sound_events.escuchar_fx(self.sonido_paso)

            self.ultimo_sonido = ahora

    def __historial__char__(self, char_obst: str) -> str:
        
        traspasable = maps_events.es_traspasable(self.nivel_actual, char_obst)
        if not traspasable:
            return " "

        # Si el obstaculo es diferente de el historial inicial es decir " "
        if char_obst != " ":

            # Se verificara que el historial tambien sea asi, si no,  se retorna el historial
            if self.historial_char != " ":
                return self.historial_char

            # Si es igual se guarda el obstaculo para pasar por arriba de el en el historial
            # y se retorna " "
            self.historial_char = char_obst
            return " "

        # Si el historial es diferente de " "
        if self.historial_char != " ":

            # Se retorna el valor del historial y se limpia la variable
            char_return = self.historial_char
            self.historial_char = " "

            return char_return
        
        
        #return char_obst
        return self.historial_char

    def __change__nivel__(self, nivel_cambio: int):
        self.sonido_paso = maps_events.maps.get(nivel_cambio)["pasos"]
        self.nivel_actual = nivel_cambio

    def __y__move__(self, linea_destino: str, ubicacion_actual: int, char_player: str):
        """
        Docstring for __y__move__
        
        :param linea_destino: Se refiere a la linea donde se le aplicara el reemplazo del personaje
        :type linea_destino: str
        :param ubicacion_actual: Donde esta ubicado actualmente el personaje
        :type ubicacion_actual: int
        :param char_player: El caracter que represetna el personaje
        :type char_player: str
        """
        ###########################

        replace_line = ""
        index_line = 0

        ############ Se itera por cada caracter donde va el jugador
        for char_ in linea_destino:

            ####### Si coincide donde el jugador se encuentra en la misma altura se mueve hacia alli
            if index_line == ubicacion_actual:
                char_ = char_player

            index_line += 1
            replace_line += char_

        return replace_line

    def mov_player(self, map_: str, key):

        if key not in "wasd":
            return map_

        self.__pasos__()

        char_player = self.personaje
        location_player = map_.index(char_player)

        if key == "a":

            izquierda_obst_index = location_player - 1
            izquierda_obst = map_[izquierda_obst_index]

            char_replace = self.__historial__char__(izquierda_obst)

            evento_retorno = maps_events.procesar_evento(map_, self.nivel_actual, izquierda_obst, izquierda_obst_index)
            
            if evento_retorno:

                if "map" in evento_retorno:
                    return evento_retorno[1]
                
                elif "nivel" in evento_retorno:
                    self.__change__nivel__(evento_retorno[1])
                    return evento_retorno[2]


            replace_index = izquierda_obst_index
        
        elif key == "d":

            derecha_obst_index = location_player + 1
            derecha_obst = map_[derecha_obst_index]
            
            char_replace = self.__historial__char__(derecha_obst)

            evento_retorno = maps_events.procesar_evento(map_, self.nivel_actual, derecha_obst, derecha_obst_index)
            
            if evento_retorno:

                if "map" in evento_retorno:
                    return evento_retorno[1]
                
                elif "nivel" in evento_retorno:
                    self.__change__nivel__(evento_retorno[1])
                    return evento_retorno[2]

            replace_index = derecha_obst_index
        
        elif key == "w":

            map_tmp = map_.split("\n")
            idndex_w = 0

            new_only_ws = []
            for x in map_tmp:

                if char_player in x:

                    ####### Se obtiene la linea donde el usuario se quiere mover en y
                    donde_va_el_player_index = idndex_w - 1 # Linea completa en INDEX dentro del map
                    donde_va_el_player = map_tmp[donde_va_el_player_index] # linea en str

                    player_ahora: int = x.index(char_player) ##### Index de la linea actual en la que se encuentra el usuario

                    arriba_obst = donde_va_el_player[player_ahora] ######### Caracter donde caeria


                    evento_retorno = maps_events.procesar_evento(map_, self.nivel_actual, arriba_obst, donde_va_el_player_index)
                    
                    if evento_retorno:

                        if "map" in evento_retorno:
                            return evento_retorno[1]
                        
                        elif "nivel" in evento_retorno:
                            self.__change__nivel__(evento_retorno[1])
                            return evento_retorno[2]
                        

                    new_only_ws[donde_va_el_player_index] = self.__y__move__(
                        donde_va_el_player,
                        player_ahora,
                        char_player
                    )

                    new_only_ws.append(self.__y__move__(
                        linea_destino = x,
                        ubicacion_actual = player_ahora,
                        char_player = self.__historial__char__(arriba_obst)
                    ))

                    continue
                
                new_only_ws.append(x)
                idndex_w += 1
            
            return "\n".join(new_only_ws)

        elif key == "s":

            map_tmp = map_.split("\n")
            idndex_w = 0
            saltar_siguiente_linea = False

            new_only_ws = []
            for x in map_tmp:

                if char_player in x:

                    ####### Se obtiene la linea donde el usuario se quiere mover en y
                    donde_va_el_player_index = idndex_w + 1 # Linea completa en INDEX dentro del map
                    donde_va_el_player = map_tmp[donde_va_el_player_index] # linea en str


                    player_ahora: int = x.index(char_player) ##### Index de la linea actual en la que se encuentra el usuario

                    abajo_obst = donde_va_el_player[player_ahora] ######### Caracter donde caeria


                    evento_retorno = maps_events.procesar_evento(map_, self.nivel_actual, abajo_obst, donde_va_el_player_index)
                    
                    if evento_retorno:

                        if "map" in evento_retorno:
                            return evento_retorno[1]
                        
                        elif "nivel" in evento_retorno:
                            self.__change__nivel__(evento_retorno[1])
                            return evento_retorno[2]


                    new_only_ws.append(self.__y__move__(
                        linea_destino = x,
                        ubicacion_actual = player_ahora,
                        char_player = self.__historial__char__(abajo_obst)
                    ))

                    new_only_ws.append(self.__y__move__(
                        donde_va_el_player,
                        player_ahora,
                        char_player
                    ))

                    saltar_siguiente_linea = True
                    continue
                
                if saltar_siguiente_linea:
                    saltar_siguiente_linea = False
                    continue

                new_only_ws.append(x)
                idndex_w += 1
            
            return "\n".join(new_only_ws)

        new_ = ""
        indx = 0
        
        for char_map_ in map_:
            
            if indx == location_player:
                char_map_ = char_replace

            if indx == replace_index:
                char_map_ = char_player

            new_ += char_map_
            indx += 1
        
        return new_

    def __str__(self):
        stats = f"Nombre: {self.nombre}\nNivel actual: {self.nivel_actual}"
        return stats

jugador_info = ui_screen.menu_principal()
jugador1 = Personaje(**jugador_info)

system("cls")

map_ = maps_events.retornar_mapa(jugador1.nivel_actual)
print(map_)


def ui_ingame(key):
    global map_

    key = str(key.char)
    system("cls")

    map_ = jugador1.mov_player(map_, key)

    print(map_)
    print(jugador1)

def on_press(key):
    try:
        ui_ingame(key)
    except AttributeError:
        print(f'Special key pressed: {key}')

# Collect events until stopped
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
