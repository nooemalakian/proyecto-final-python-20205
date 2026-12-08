from colorama import Fore, Style
from colores import mostrar_error
from productos import (actualizar_producto, buscar_producto, eliminar_producto, registrar_producto, ver_productos)
from registro_log import registrar_log
from reportes import reporte_stock

# Función principal que gestiona el menú principal y las opciones disponibles del programa

def mostrar_menu():
    """Muestra las opciones del menú y ejecuta la opción elegida."""
    while True:
        print(Fore.MAGENTA + Style.BRIGHT + "\n🌸 ===== MENÚ PRINCIPAL ===== 🌸")
        print(Fore.MAGENTA + Style.BRIGHT + "1." + Style.RESET_ALL + " Registrar producto")
        print(Fore.MAGENTA + Style.BRIGHT + "2." + Style.RESET_ALL + " Ver productos")
        print(Fore.MAGENTA + Style.BRIGHT + "3." + Style.RESET_ALL + " Buscar producto por ID")
        print(Fore.MAGENTA + Style.BRIGHT + "4." + Style.RESET_ALL + " Actualizar producto")
        print(Fore.MAGENTA + Style.BRIGHT + "5." + Style.RESET_ALL + " Eliminar producto")
        print(Fore.MAGENTA + Style.BRIGHT + "6." + Style.RESET_ALL + " Consultar reporte de stock bajo")
        print(Fore.MAGENTA + Style.BRIGHT + "0. " + Style.RESET_ALL + "Salir")
        opcion = input(f"{Fore.MAGENTA}{Style.BRIGHT}🌸 Elegí una opción: {Style.RESET_ALL}").strip()
        match opcion:
            case "0":
                registrar_log("INFO", "Programa finalizado.")
                print("=" * 45)
                print(Fore.MAGENTA + Style.BRIGHT + "🌸 ¡Gracias por utilizar nuestro sistema! 🌸")
                print("=" * 45)
                break
            case "1":
                registrar_producto()
            case "2":
                ver_productos()
            case "3":
                buscar_producto()
            case "4":
                actualizar_producto()
            case "5":
                eliminar_producto()
            case "6":
                reporte_stock()
            case _:
                mostrar_error(Fore.MAGENTA + Style.BRIGHT + "Opción no válida. Por favor, intentá de nuevo eligiendo un número del 0 al 6.")
