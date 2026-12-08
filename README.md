# 🌸 Sistema de inventario

> Proyecto final de un curso de Python - Talento Tech GCBA, comisión 26205.

Aplicación de consola para administrar productos y consultar el stock de un inventario. Los datos se guardan en una base SQLite.

## Funcionalidades

- Registrar, listar, buscar, modificar y eliminar productos.
- Consultar productos con stock bajo.
- Validar los datos ingresados antes de guardarlos.
- Guardar los cambios en `inventario.db` y registrar actividad en `logs/`.

## Tecnologías

`Python 3.10+` · `SQLite3` · `Colorama`

## Cómo ejecutar el programa

Desde esta carpeta, instalá la dependencia e iniciá el programa:

```powershell
python -m pip install -r requirements.txt
python main.py
```

El menú permite elegir cada operación. Para salir, seleccioná `0`.

## Organización del proyecto

| Archivo | Función |
| --- | --- |
| `main.py` | Inicia el programa y prepara la base de datos. |
| `menu.py` | Muestra el menú y dirige cada opción. |
| `productos.py` | Registra, consulta, actualiza y elimina productos. |
| `reportes.py` | Genera el reporte de stock bajo. |
| `validaciones.py` | Valida los datos ingresados. |
| `base_datos.py` | Ejecuta las consultas y crea la tabla de productos. |
| `colores.py` | Aplica colores a los mensajes de consola. |
| `registro_log.py` | Guarda la actividad del programa en `logs/`. |
| `inventario.db` | Base de datos SQLite del inventario. |

La tabla de productos se crea automáticamente al iniciar el programa si todavía no existe.
