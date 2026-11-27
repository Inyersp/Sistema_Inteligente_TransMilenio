
import csv
import os
from collections import Counter

CARPETA = "datos"


def leer_archivo(nombre):
    ruta = os.path.join(CARPETA, nombre)

    with open(ruta, "r", encoding="utf-8-sig", newline="") as archivo:
        return list(csv.DictReader(archivo))


print("=" * 55)
print(" ANALISIS DE RUTAS Y ESTACIONES GTFS")
print("=" * 55)

# 1. Identificar operadores
agencias = leer_archivo("agency.txt")

print("\nOPERADORES ENCONTRADOS:")

for agencia in agencias:
    print(
        agencia["agency_id"],
        "-",
        agencia["agency_name"]
    )

# 2. Identificar rutas troncales
rutas = leer_archivo("routes.txt")

rutas_troncales = [
    ruta for ruta in rutas
    if ruta["agency_id"] == "1"
]

print("\nTOTAL DE RUTAS TRONCALES:")
print(len(rutas_troncales))

print("\nPRIMERAS 15 RUTAS:")

for ruta in rutas_troncales[:15]:
    print(
        ruta["route_short_name"],
        "-",
        ruta["route_long_name"],
        "- ID:",
        ruta["route_id"]
    )

# 3. Identificar estaciones de interés
estaciones = leer_archivo("stops.txt")

busquedas = [
    "Portal Norte",
    "Calle 100",
    "Héroes",
    "Museo Nacional",
    "Avenida Jiménez"
]

print("\nESTACIONES DE INTERES:")

for termino in busquedas:

    encontradas = [
        estacion for estacion in estaciones
        if termino.lower() in estacion["stop_name"].lower()
    ]

    print("\n", termino)

    if encontradas:
        for estacion in encontradas[:5]:
            print(
                estacion["stop_name"],
                "| ID:",
                estacion["stop_id"],
                "| Tipo:",
                estacion["location_type"]
            )
    else:
        print("No encontrada con ese nombre.")

# 4. Contar viajes por ruta
viajes = leer_archivo("trips.txt")

conteo = Counter(
    viaje["route_id"] for viaje in viajes
)

print("\nVIAJES DE LAS PRIMERAS 10 RUTAS:")

for ruta in rutas_troncales[:10]:
    print(
        ruta["route_short_name"],
        ":",
        conteo[ruta["route_id"]],
        "viajes"
    )

print("\nANALISIS FINALIZADO")
