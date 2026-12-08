from base_datos import ejecutar_consulta
from colores import mostrar_color
from productos import mostrar_tabla
from registro_log import registrar_log
from validaciones import pedir_entero

# Función para consultar stock en la BDD

def reporte_stock():
    """Muestra productos desde base_datos.py cuya cantidad (stock) no supera el límite indicado."""
    print(mostrar_color("CONSULTAR REPORTE DE STOCK BAJO"))
    limite = pedir_entero("Mostrar productos con cantidad de stock igual o menor a")
    # La consulta devuelve solo productos que llegan al límite o quedan por debajo del número establecido por el usuario
    productos = ejecutar_consulta(
        "SELECT * FROM productos WHERE cantidad <= ? ORDER BY cantidad", (limite,), traer_datos=True
    )
    mostrar_tabla(productos)
    registrar_log("INFO", f"Reporte de stock hasta cantidad {limite}.")
