
import csv
from collections import defaultdict

print("=" * 60)
print(" VERIFICACION DEL ORDEN DE STOP_TIMES")
print("=" * 60)

ruta = "datos/stop_times.txt"

viajes_vistos = set()

viaje_anterior = None

viajes_repetidos = 0
cambios_viaje = 0
registros = 0

secuencia_anterior = {}

secuencias_incorrectas = 0

with open(
    ruta,
    "r",
    encoding="utf-8-sig",
    newline=""
) as archivo:

    lector = csv.DictReader(archivo)

    for fila in lector:

        registros += 1

        trip_id = fila["trip_id"]
        secuencia = int(fila["stop_sequence"])

        # Detectar cambios de viaje
        if trip_id != viaje_anterior:

            cambios_viaje += 1

            # Comprobar si el viaje ya habia aparecido
            if trip_id in viajes_vistos:
                viajes_repetidos += 1

            viajes_vistos.add(trip_id)

            viaje_anterior = trip_id

        # Comprobar orden de secuencia
        if trip_id in secuencia_anterior:

            if secuencia <= secuencia_anterior[trip_id]:
                secuencias_incorrectas += 1

        secuencia_anterior[trip_id] = secuencia

        # Mostrar progreso
        if registros % 1000000 == 0:
            print("Registros revisados:", registros)


print("\nRESULTADOS")
print("-" * 60)

print("Registros revisados:", registros)

print("Viajes diferentes:", len(viajes_vistos))

print("Cambios de viaje:", cambios_viaje)

print("Viajes que reaparecen:", viajes_repetidos)

print("Secuencias incorrectas:", secuencias_incorrectas)

print("\nVERIFICACION FINALIZADA")
