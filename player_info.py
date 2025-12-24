import requests, platform, winreg, json, os, ctypes, getpass

informacion_jugador = {}

def buscar_informacion(url: str) -> dict:

    try:
        web_url = requests.get(url)
        web_url = web_url.text

        web_url = json.loads(web_url)    
    except:
        return None
    
    return web_url

def get_full_name():
    name = ctypes.create_unicode_buffer(256)
    size = ctypes.c_ulong(len(name))
    # 3 = NameDisplay (nombre completo)
    if ctypes.windll.secur32.GetUserNameExW(3, name, ctypes.byref(size)):
        return name.value
    return getpass.getuser()

key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows NT\CurrentVersion")
propietario, _ = winreg.QueryValueEx(key, "RegisteredOwner")

informacion_jugador["correo_usuario"] = propietario
informacion_jugador["nombre_equipo"] = platform.node()
informacion_jugador["usuario_actual"] = os.getlogin()
informacion_jugador["nombre_completo"] = get_full_name()

informacion_ip = buscar_informacion("https://ipinfo.io")
