
# ==========================================
# SISTEMA INTELIGENTE DE TRANSMILENIO
# BASE DE CONOCIMIENTO
# ==========================================

# Estaciones y conexiones del sistema
# Modelo académico simplificado

conexiones = {
    "Portal Norte": [
        "Toberin"
    ],

    "Toberin": [
        "Portal Norte",
        "Calle 127"
    ],

    "Calle 127": [
        "Toberin",
        "Pepe Sierra"
    ],

    "Pepe Sierra": [
        "Calle 127",
        "Calle 100"
    ],

    "Calle 100": [
        "Pepe Sierra",
        "Virrey"
    ],

    "Virrey": [
        "Calle 100",
        "Calle 85"
    ],

    "Calle 85": [
        "Virrey",
        "Héroes"
    ],

    "Héroes": [
        "Calle 85",
        "Calle 76"
    ],

    "Calle 76": [
        "Héroes",
        "Flores"
    ],

    "Flores": [
        "Calle 76",
        "Calle 72"
    ],

    "Calle 72": [
        "Flores",
        "Calle 63"
    ],

    "Calle 63": [
        "Calle 72",
        "Calle 57"
    ],

    "Calle 57": [
        "Calle 63",
        "Marly"
    ],

    "Marly": [
        "Calle 57",
        "Calle 45"
    ],

    "Calle 45": [
        "Marly",
        "Avenida Jiménez"
    ],

    "Avenida Jiménez": [
        "Calle 45",
        "Museo Nacional"
    ],

    "Museo Nacional": [
        "Avenida Jiménez"
    ]
}



# ==========================================
# REGLAS LOGICAS DEL SISTEMA
# ==========================================

# REGLA 1:
# SI una estacion pertenece a la base de conocimiento
# ENTONCES la estacion existe.

def estacion_existe(estacion):
    return estacion in conexiones


# REGLA 2:
# SI el destino aparece entre las conexiones del origen
# ENTONCES existe una conexion directa.

def existe_conexion(origen, destino):
    return destino in conexiones.get(origen, [])


# REGLA 3:
# SI una estacion existe
# ENTONCES se pueden consultar sus estaciones vecinas.

def obtener_conexiones(estacion):
    return conexiones.get(estacion, [])


# REGLA 4:
# SI todas las estaciones de una ruta existen
# Y cada estacion consecutiva esta conectada
# ENTONCES la ruta es valida.

def ruta_valida(ruta):

    if not ruta:
        return False

    for estacion in ruta:

        if not estacion_existe(estacion):
            return False

    for i in range(len(ruta) - 1):

        if not existe_conexion(ruta[i], ruta[i + 1]):
            return False

    return True


# REGLA 5:
# SI existe una ruta valida
# ENTONCES se puede calcular su numero de tramos.

def contar_tramos(ruta):

    if not ruta_valida(ruta):
        return 0

    return len(ruta) - 1
