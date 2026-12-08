from base_datos import ejecutar_consulta, eliminar_y_compactar_producto
from colores import mostrar_aviso, mostrar_error, mostrar_exito, mostrar_color
from registro_log import registrar_log
from validaciones import confirmar, pedir_decimal, pedir_entero, pedir_nombre, pedir_texto

# Funciones que definen las acciones a ejecutarse a pedido del usuario desde el menú principal

def mostrar_tabla(productos):
    """Muestra los productos cargados en formato de tabla."""
    if not productos:
        mostrar_aviso("No hay ningún producto para mostrar con esas características. Puedes agregar más productos eligiendo la opción 1, o ver la lista completa de productos con la opción 2.")
        return

    encabezado = f"🌸 {'ID':<5}{'NOMBRE':<22}{'CANTIDAD':<12}  {'PRECIO':<12}{'CATEGORÍA':<16}DESCRIPCIÓN"
    print(encabezado)
    print(mostrar_color("-" * 90))

    for producto in productos:
        id_, nombre, descripcion, cantidad, precio, categoria = producto
        print(
            f"🌸 {id_:<5}{nombre[:20]:<22}{cantidad:<12}  "
            f"${precio:<11.2f}{(categoria or '')[:14]:<16}{descripcion or ''}"
        )

    print(mostrar_color("-" * 90))
    print(f"🌸 Total: {mostrar_color(str(len(productos)))} producto(s)")

def obtener_producto_por_id(id_producto):
    """Obtiene los datos de productos específicos por su ID."""
    # El ID se pasa como dato separado para que no se mezcle con SQL.
    resultado = ejecutar_consulta(
        "SELECT * FROM productos WHERE id = ?", (id_producto,), traer_datos=True
    )
    return resultado[0] if resultado else None

def registrar_producto():
    """Pide los datos necesarios para registrar un producto nuevo en base_datos.py."""
    print(mostrar_color("🌸 1. REGISTRAR PRODUCTO"))
    nombre = pedir_nombre("Nombre").capitalize()
    descripcion = pedir_texto("Descripción (opcional)", obligatorio=False).capitalize()
    cantidad = pedir_entero("Cantidad")
    precio = pedir_decimal("Precio")
    categoria = pedir_nombre("Categoría (opcional)", obligatorio=False).capitalize()
    # SQLite asigna el ID automáticamente, los datos se pasan en una tupla.
    sql = "INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria) VALUES (?, ?, ?, ?, ?)"
    filas = ejecutar_consulta(sql, (nombre, descripcion, cantidad, precio, categoria))
    if filas > 0:
        mostrar_exito(f"Producto '{nombre}' registrado correctamente.")
        registrar_log("INFO", f"Producto registrado: {nombre}")

def ver_productos():
    """Consulta base_datos.py y muestra todos los productos."""
    print(mostrar_color("🌸 === LISTADO DE PRODUCTOS === 🌸"))
    productos = ejecutar_consulta("SELECT * FROM productos ORDER BY id", traer_datos=True)
    mostrar_tabla(productos)
    registrar_log("INFO", "Se consultó el listado de productos.")

def buscar_producto():
    """Busca en base_datos.py y muestra un producto seleccionado por su ID."""
    print(mostrar_color("🌸 === BUSCAR PRODUCTO === 🌸"))
    id_producto = pedir_entero(mostrar_color("🌸 ID del producto"), minimo=1)
    producto = obtener_producto_por_id(id_producto)
    if producto is None:
        mostrar_error(f"No existe un producto con ID {id_producto}. Puedes ver la lista completa de productos en la opción 2.")
        return
    mostrar_tabla([producto])
    registrar_log("INFO", f"Búsqueda de producto por ID: {id_producto}")

def actualizar_producto():
    """Actualiza los datos de un producto identificado por su ID."""
    print(mostrar_color("🌸 === ACTUALIZAR PRODUCTO === 🌸"))
    id_producto = pedir_entero(mostrar_color("🌸 ID del producto a actualizar"), minimo=1)
    producto = obtener_producto_por_id(id_producto)
    
    if producto is None:
        mostrar_error(f"No existe un producto con ID {id_producto}. Puedes ver la lista completa de productos en la opción 2.")
        return
    _, nombre, descripcion, cantidad, precio, categoria = producto
    
    mostrar_aviso("Podés presionar Enter para mantener el valor actual.")
    # Si se deja un campo vacío, las validaciones conservan el valor anterior
    nuevo_nombre = pedir_nombre("Nombre", actual=nombre).capitalize()
    nueva_descripcion = pedir_texto("Descripción", actual=descripcion or "").capitalize()
    nueva_cantidad = pedir_entero("Cantidad", actual=cantidad)
    nuevo_precio = pedir_decimal("Precio", actual=precio)
    nueva_categoria = pedir_nombre("Categoría", actual=categoria or "", obligatorio=False).capitalize()
    
    sql = """UPDATE productos
             SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
             WHERE id = ?"""
    filas = ejecutar_consulta(sql, (nuevo_nombre, nueva_descripcion, nueva_cantidad,
                                    nuevo_precio, nueva_categoria, id_producto))
    
    if filas > 0:
        mostrar_exito(f"Producto actualizado correctamente.\n🌸 ID: {id_producto},\n🌸 NOMBRE: {nombre}")
        registrar_log("INFO", f"Producto actualizado: ID {id_producto}")


def eliminar_producto():
    """Elimina un producto después de pedir confirmación del usuario."""
    print(mostrar_color("🌸 === ELIMINAR PRODUCTO === 🌸"))
    id_producto = pedir_entero(mostrar_color("🌸 ID del producto a eliminar"), minimo=1)
    producto = obtener_producto_por_id(id_producto)
    
    if producto is None:
        mostrar_error(f"No existe un producto con ID {id_producto}. Puedes ver la lista completa de productos en la opción 2.")
        return
    
    mostrar_tabla([producto])
    nombre = producto[1]
    mostrar_aviso(
        f"Estás seguro de que quieres eliminar el producto {nombre}? Esta acción es irreversible.",
        fin=" "    
    )
    
    if not confirmar():
        mostrar_exito("Eliminación cancelada.")
        return
    # La base borra el producto y compacta los IDs en una misma transacción
    filas = eliminar_y_compactar_producto(id_producto)
    if filas > 0:
        mostrar_exito(f"Producto {nombre} eliminado correctamente.")
        registrar_log("WARNING", f"Producto eliminado: ID {id_producto}")
