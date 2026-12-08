import sqlite3
from config import RUTA_DB
from colores import mostrar_error
from registro_log import registrar_log

# Conexión con la base de datos para consultar, agregar, eliminar y ordenar productos dentro de una tabla.
# Cada consulta o acción realizada a la BDD queda registrada en registro_log.py

def ejecutar_consulta(sql, parametros=(), traer_datos=False):
    """Ejecuta una consulta en SQLite3 y finaliza la conexión al terminar."""
    conexion = sqlite3.connect(RUTA_DB)
    try:
        cursor = conexion.cursor()
        cursor.execute(sql, parametros)
        if traer_datos:
            return cursor.fetchall()
        conexion.commit()
        return cursor.rowcount
    except sqlite3.Error as e:
        mostrar_error(f"Error en la base de datos: {e}")
        registrar_log("ERROR", f"Base de datos: {e}")
        return [] if traer_datos else 0
    finally:
        conexion.close()


def eliminar_y_compactar_producto(id_producto):
    """Elimina un producto y compacta los IDs en una transacción."""
    conexion = sqlite3.connect(RUTA_DB)
    try:
        cursor = conexion.cursor()
        # Eliminar un producto y ordenar los nuevos IDs en una sola operación.
        cursor.execute("BEGIN TRANSACTION")
        cursor.execute("DELETE FROM productos WHERE id = ?", (id_producto,))
        filas = cursor.rowcount

        if filas > 0:
            cursor.execute(
                "UPDATE productos SET id = id - 1 WHERE id > ?",
                (id_producto,)
            )
            # Se borra el registro de sqlite_sequence para que AUTOINCREMENT tome como referencia el ID máximo actual luego de eliminar cualquier producto.
            cursor.execute(
                "DELETE FROM sqlite_sequence WHERE name = ?",
                ("productos",)
            )

        conexion.commit()
        return filas
    except sqlite3.Error as e:
        # Si falla una consulta, se deshacen los cambios de la transacción.
        conexion.rollback()
        mostrar_error(f"Error en la base de datos: {e}")
        registrar_log("ERROR", f"Base de datos: {e}")
        return 0
    finally:
        conexion.close()


def crear_tabla():
    """Crea la tabla productos si todavía no existe."""
    sql = """
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT
        )
    """
    ejecutar_consulta(sql)
    registrar_log("INFO", "Tabla productos verificada.")
