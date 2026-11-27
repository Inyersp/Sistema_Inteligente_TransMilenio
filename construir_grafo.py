
# ============================================================
# SISTEMA INTELIGENTE DE TRANSMILENIO
# CONSTRUCCION DEL GRAFO GTFS CON SQLITE
# VERSION CORREGIDA
# ============================================================

import csv
import json
import os
import sqlite3
from collections import defaultdict

# ------------------------------------------------------------
# CONFIGURACION
# ------------------------------------------------------------

CARPETA = "datos"
BASE_TEMPORAL = "gtfs_temporal.db"
ARCHIVO_SALIDA = "grafo_transmilenio.json"

# ------------------------------------------------------------
# LECTURA DE ARCHIVOS GTFS
# ------------------------------------------------------------

def leer_archivo(nombre):

    ruta = os.path.join(CARPETA, nombre)

    if not os.path.exists(ruta):
        raise FileNotFoundError(
            f"No se encontro el archivo: {ruta}"
        )

    with open(
        ruta,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as archivo:

        lector = csv.DictReader(archivo)

        for fila in lector:
            yield fila


# ------------------------------------------------------------
# 1. IDENTIFICAR RUTAS TRONCALES
# ------------------------------------------------------------

print("=" * 65)
print(" CONSTRUCCION DEL GRAFO TRANSMILENIO CON SQLITE")
print("=" * 65)

rutas = {}

for fila in leer_archivo("routes.txt"):

    if fila["agency_id"] == "1":

        rutas[fila["route_id"]] = fila["route_short_name"]

print("\nRutas troncales:", len(rutas))


# ------------------------------------------------------------
# 2. IDENTIFICAR VIAJES TRONCALES
# ------------------------------------------------------------

viajes = {}

for fila in leer_archivo("trips.txt"):

    route_id = fila["route_id"]

    if route_id in rutas:

        viajes[fila["trip_id"]] = route_id

print("Viajes troncales:", len(viajes))


# ------------------------------------------------------------
# 3. CARGAR ESTACIONES Y PLATAFORMAS
# ------------------------------------------------------------

estaciones = {}

for fila in leer_archivo("stops.txt"):

    stop_id = fila["stop_id"]

    estaciones[stop_id] = {
        "nombre": fila["stop_name"],
        "padre": fila["parent_station"],
        "tipo": fila["location_type"]
    }

print("Estaciones y paradas:", len(estaciones))


# ------------------------------------------------------------
# 4. NORMALIZAR IDENTIFICADORES
# ------------------------------------------------------------

def obtener_estacion(stop_id):

    datos = estaciones.get(stop_id)

    if datos is None:
        return stop_id

    padre = datos["padre"]

    if padre and padre in estaciones:
        return padre

    return stop_id


nombres = {}

for stop_id, datos in estaciones.items():

    estacion_id = obtener_estacion(stop_id)

    if estacion_id not in nombres:

        principal = estaciones.get(estacion_id, datos)

        nombres[estacion_id] = principal["nombre"]


# ------------------------------------------------------------
# 5. CREAR BASE DE DATOS SQLITE
# ------------------------------------------------------------

if os.path.exists(BASE_TEMPORAL):
    os.remove(BASE_TEMPORAL)

conexion_db = sqlite3.connect(BASE_TEMPORAL)

cursor = conexion_db.cursor()

cursor.execute("""
    CREATE TABLE stop_times (
        trip_id TEXT,
        secuencia INTEGER,
        stop_id TEXT
    )
""")

print("\nBase de datos temporal creada.")


# ------------------------------------------------------------
# 6. IMPORTAR STOP_TIMES ORDENADAMENTE
# ------------------------------------------------------------

print("\nImportando registros de stop_times.txt...")
print("Este proceso puede tardar varios minutos.")

lote = []

registros = 0
registros_troncales = 0

for fila in leer_archivo("stop_times.txt"):

    registros += 1

    trip_id = fila["trip_id"]

    # Solo importar viajes troncales
    if trip_id not in viajes:
        continue

    lote.append((
        trip_id,
        int(fila["stop_sequence"]),
        fila["stop_id"]
    ))

    registros_troncales += 1

    # Insertar por lotes para controlar memoria
    if len(lote) >= 50000:

        cursor.executemany(
            "INSERT INTO stop_times VALUES (?, ?, ?)",
            lote
        )

        conexion_db.commit()

        lote.clear()

    if registros % 1000000 == 0:

        print(
            "Registros revisados:",
            registros
        )


# Insertar registros restantes
if lote:

    cursor.executemany(
        "INSERT INTO stop_times VALUES (?, ?, ?)",
        lote
    )

    conexion_db.commit()

    lote.clear()


print("\nImportacion finalizada.")

print("Registros totales:", registros)

print("Registros troncales:", registros_troncales)


# ------------------------------------------------------------
# 7. CREAR INDICE PARA ORDENAR LOS VIAJES
# ------------------------------------------------------------

print("\nOrdenando registros mediante SQLite...")

cursor.execute("""
    CREATE INDEX idx_viajes
    ON stop_times (trip_id, secuencia)
""")

conexion_db.commit()


# ------------------------------------------------------------
# 8. CONSTRUIR EL GRAFO
# ------------------------------------------------------------

grafo = defaultdict(set)

rutas_conexion = defaultdict(set)

viajes_procesados = 0
conexiones_validas = 0

viaje_actual = None
paradas_viaje = []


def procesar_viaje(trip_id, paradas):

    global viajes_procesados
    global conexiones_validas

    if len(paradas) < 2:
        return

    viajes_procesados += 1

    route_id = viajes[trip_id]

    nombre_ruta = rutas[route_id]

    # Las paradas ya vienen ordenadas por secuencia
    for i in range(len(paradas) - 1):

        origen = obtener_estacion(paradas[i])

        destino = obtener_estacion(paradas[i + 1])

        if origen == destino:
            continue

        grafo[origen].add(destino)

        # Registrar también el nodo de destino
        grafo[destino]

        clave = origen + "|" + destino

        rutas_conexion[clave].add(nombre_ruta)

        conexiones_validas += 1


print("\nConstruyendo conexiones...")

cursor.execute("""
    SELECT trip_id, stop_id
    FROM stop_times
    ORDER BY trip_id, secuencia
""")

for trip_id, stop_id in cursor:

    if viaje_actual is None:

        viaje_actual = trip_id

    if trip_id != viaje_actual:

        procesar_viaje(
            viaje_actual,
            paradas_viaje
        )

        paradas_viaje = []

        viaje_actual = trip_id

    paradas_viaje.append(stop_id)


# Procesar ultimo viaje
if viaje_actual is not None:

    procesar_viaje(
        viaje_actual,
        paradas_viaje
    )


# ------------------------------------------------------------
# 9. PREPARAR GRAFO FINAL
# ------------------------------------------------------------

grafo_final = {

    estacion: sorted(list(destinos))

    for estacion, destinos in grafo.items()
}


rutas_finales = {

    clave: sorted(list(servicios))

    for clave, servicios in rutas_conexion.items()
}


resultado = {

    "estaciones": nombres,

    "conexiones": grafo_final,

    "rutas_conexion": rutas_finales

}


# ------------------------------------------------------------
# 10. GUARDAR ARCHIVO JSON
# ------------------------------------------------------------

with open(
    ARCHIVO_SALIDA,
    "w",
    encoding="utf-8"
) as archivo:

    json.dump(
        resultado,
        archivo,
        ensure_ascii=False,
        indent=2
    )


# ------------------------------------------------------------
# 11. CERRAR BASE DE DATOS
# ------------------------------------------------------------

conexion_db.close()


# ------------------------------------------------------------
# 12. RESULTADOS
# ------------------------------------------------------------

total_conexiones = sum(
    len(destinos)
    for destinos in grafo_final.values()
)

print("\n" + "=" * 65)
print(" RESULTADOS DE LA CONSTRUCCION")
print("=" * 65)

print("Rutas troncales:", len(rutas))

print("Viajes troncales identificados:", len(viajes))

print("Registros revisados:", registros)

print("Registros troncales importados:", registros_troncales)

print("Viajes procesados:", viajes_procesados)

print("Nodos con conexiones:", len(grafo_final))

print("Conexiones dirigidas unicas:", total_conexiones)

print("Archivo generado:", ARCHIVO_SALIDA)

print("\nPROCESO FINALIZADO CORRECTAMENTE")
print("=" * 65)
