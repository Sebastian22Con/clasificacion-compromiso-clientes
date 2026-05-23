# ---------------------------------------------------------
# Nombre del estudiante: Jhoan Sebastián Contreras Pineda
# Grupo: 213022
# Programa: Ingeniería de Sistemas
# Código Fuente: Autoría propia
# ---------------------------------------------------------

# Matriz con datos de sesiones
# Formato: [ID Cliente, Duración (segundos), Eventos Clics]

sesiones = [
    ["C001", 250, 12],
    ["C002", 45, 2],
    ["C003", 120, 5],
    ["C004", 300, 15],
    ["C005", 70, 1]
]


def clasificar_compromiso(duracion, clics):
    """
    Clasifica el nivel de compromiso de una sesión.
    
    Parámetros:
    duracion (int): Duración de la sesión en segundos.
    clics (int): Cantidad de eventos clics.

    Retorna:
    str: Nivel de compromiso ("Alto", "Medio" o "Bajo")
    """

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Generación del informe
print("\n--- INFORME DE COMPROMISO DE SESIONES ---")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print(f"Cliente: {id_cliente} -> Compromiso: {clasificacion}")
