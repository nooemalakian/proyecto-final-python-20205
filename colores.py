from colorama import Fore, Style, init

# Funciones predefinidas para agregar color y aportar facilidad de lectura para el usuario.

init(autoreset=True)

def mostrar_exito(texto, fin="\n"):
    """Función que devuelve color verde para operaciones exitosas."""
    print(Fore.GREEN + f"✔ {texto}")

def mostrar_error(texto, fin="\n"):
    """Función que devuelve color rojo para operaciones fallidas o errores."""
    print(Fore.RED + f"✘ {texto}")

def mostrar_aviso(texto, fin="\n"):
    """Función que devuelve color amarillo para darle un aviso al usuario."""
    print(Fore.YELLOW + f"(!) Atención: {texto}", end=fin)

def mostrar_color(texto, fin="\n"):
    """Función general para darle color al deployment en consola."""
    return Fore.MAGENTA + Style.BRIGHT + texto + Style.RESET_ALL
