from base_datos import crear_tabla
from menu import mostrar_menu
from registro_log import registrar_log

# Archivo principal para ejecutar el programa

def main():
    """Prepara la base de datos e inicia el menú principal."""
    crear_tabla()
    registrar_log("INFO", "Programa iniciado.")
    mostrar_menu()

if __name__ == "__main__":
    main()