import maps_events


mapa_a_escanear: int = int(input("Introduce el mapa a obtener el index de los archivos: "))
eventos_del_mapa: list = maps_events.events_maps.get(mapa_a_escanear)

index_ = 0
eventos_index = {}
for char_ in maps_events.maps_tiles[mapa_a_escanear]:

    if char_ in eventos_del_mapa and char_ != "=":
        
        if char_ not in eventos_index:
            eventos_index[char_] = [str(index_)]
        
        else:
            eventos_index[char_].append(str(index_))
        
    index_ += 1

for key, value in eventos_index.items():
    value = ", ".join(value)
    print(f"{key}: {value}")
    