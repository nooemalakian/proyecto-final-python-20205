from colores import mostrar_error

# Funciones para validar los datos ingresados por el usuario

def pedir_nombre(mensaje, actual=None, obligatorio=True):
    """Pide un nombre al usuario con letras, números, espacios o guiones."""
    while True:
        if actual is not None:
            texto = input(f"{mensaje} [{actual}]: ").strip()
            if texto == "":
                return actual
        else:
            texto = input(f"{mensaje}: ").strip()

        if texto == "" and obligatorio:
            mostrar_error("Este campo no puede estar vacío.")
            continue
        if texto == "":
            return texto

        texto_validar = texto.replace(" ", "").replace("-", "")
        # Así no se aceptan nombres hechos solo con símbolos, como $$$ o &&&
        if not texto_validar.isalnum():
            mostrar_error("Por favor, usá solo letras, números, espacios o guiones.")
            continue
        return texto

def pedir_texto(mensaje, obligatorio=True, actual=None):
    """Pide un texto y verifica que no esté vacío cuando sea obligatorio."""
    while True:
        if actual is not None:
            texto = input(f"{mensaje} [{actual}]: ").strip()
            if texto == "":
                # Al editar, Enter conserva el dato que ya estaba guardado
                return actual
            return texto
        texto = input(f"{mensaje}: ").strip()
        if texto == "" and obligatorio:
            mostrar_error("Este campo no puede estar vacío.")
            continue
        return texto

def pedir_entero(mensaje, actual=None, minimo=0):
    """Pide un número entero igual o mayor al mínimo indicado, que por defecto es 0."""
    while True:
        if actual is not None:
            texto = input(f"{mensaje} [{actual}]: ").strip()
            if texto == "":
                return actual
        else:
            texto = input(f"{mensaje}: ").strip()
        try:
            # Si no se puede convertir a entero, se vuelve a pedir el dato
            numero = int(texto)
            if numero < minimo:
                mostrar_error(f"El número debe ser igual o mayor que {minimo}.")
                continue
            return numero
        except ValueError:
            mostrar_error("Por favor, ingresá un número entero válido.")

def pedir_decimal(mensaje, actual=None):
    """Pide un número decimal mayor que cero y acepta coma o punto como separador."""
    while True:
        if actual is not None:
            texto = input(f"{mensaje} [{actual}]: ").strip()
            if texto == "":
                return actual
        else:
            texto = input(f"{mensaje}: ").strip()
        try:
            # Se acepta coma o punto para separar números decimales
            numero = float(texto.replace(",", "."))
            if numero <= 0:
                mostrar_error("El precio debe ser mayor que cero.")
                continue
            return numero
        except ValueError:
            mostrar_error("Ingresá un número válido.")

def confirmar():
    """Utilizada para confirmar la eliminación de un producto con si/no."""
    while True:
        # La eliminación de un producto continúa solo si la respuesta es "si".
        respuesta = input("(Si/No): ").strip().lower()
        if respuesta == "si":
            return True
        elif respuesta == "no":
            return False
        else:
            mostrar_error("Respondé 'si' o 'no'.")
