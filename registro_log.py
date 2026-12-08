import os
from datetime import datetime
from config import CARPETA_LOGS, RUTA_LOG

# Función encargada de registrar en logs los movimientos realizados en la BDD.

def registrar_log(nivel, mensaje):
    """Guarda en logs movimientos particulares en una línea con fecha, nivel y descripción."""
    os.makedirs(CARPETA_LOGS, exist_ok=True)
    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linea = f"{fecha_hora} | {nivel} | {mensaje}\n"
    with open(RUTA_LOG, "a", encoding="utf-8") as archivo:
        archivo.write(linea)
