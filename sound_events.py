import pygame

pygame.mixer.init()
music_ = pygame.mixer

ambeinte = {
    "lluvia_casa": "sound_fx/lluvia_casa.mp3",
    "lluvia_patio": "sound_fx/lluvia_patio.mp3",

    "menu": "sound_fx/menu.mp3"
}


ui_sound = {
    "rayo": "sound_fx/rayo.mp3",
    "puerta": "sound_fx/puerta.mp3",

    #### NPC
    "pasos_casa": "sound_fx/pasos_casa.mp3",
    "pasos_patio": "sound_fx/pasos_patio.mp3",
    "dormir": "sound_fx/dormir.mp3"
}

def escuchar_fx(name: str) -> bool:

    name = ui_sound.get(name)
    if not name:
        return False

    try:
        fx = music_.Sound(name)
        fx.play()
    except: 
        return False

    return True

def escuchar(url: str) -> bool:

    url = ambeinte.get(url)
    if not url:
        return False

    try:
        music_.music.load(url)
        music_.music.play(-1, 0, 120)
    except: 
        return False

    return True

def detener():
    try:
        music_.music.stop()
    except:
        return False
    
    return True