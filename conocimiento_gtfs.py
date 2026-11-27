
# ==========================================
# BASE DE CONOCIMIENTO GTFS
# TRANSMILENIO
# ==========================================

import json

# Cargar el grafo generado desde GTFS
with open(
    "grafo_transmilenio.json",
    "r",
    encoding="utf-8"
) as archivo:

    datos = json.load(archivo)


# Obtener informacion del grafo
estaciones = datos["estaciones"]
conexiones = datos["conexiones"]
rutas_conexion = datos["rutas_conexion"]


# REGLA 1: verificar existencia de estacion
def estacion_existe(estacion_id):

    return estacion_id in estaciones


# REGLA 2: verificar conexion directa
def existe_conexion(origen, destino):

    return destino in conexiones.get(origen, [])


# REGLA 3: consultar estaciones conectadas
def obtener_conexiones(estacion_id):

    return conexiones.get(estacion_id, [])


# REGLA 4: validar recorrido
def ruta_valida(ruta):

    if not ruta:
        return False

    for estacion in ruta:

        if not estacion_existe(estacion):
            return False

    for i in range(len(ruta) - 1):

        if not existe_conexion(
            ruta[i],
            ruta[i + 1]
        ):
            return False

    return True
