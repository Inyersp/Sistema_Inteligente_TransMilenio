
import csv
import os

# Carpeta donde estan los archivos GTFS
CARPETA_DATOS = "datos"

# Archivos que queremos explorar
archivos = [
    "agency.txt",
    "routes.txt",
    "stops.txt",
    "trips.txt",
    "stop_times.txt",
    "feed_info.txt"
]

print("=" * 60)
print(" EXPLORADOR DE DATOS GTFS - TRANSMILENIO")
print("=" * 60)

for nombre in archivos:

    ruta = os.path.join(CARPETA_DATOS, nombre)

    print(f"\n\nARCHIVO: {nombre}")
    print("-" * 60)

    if not os.path.exists(ruta):
        print("Archivo no encontrado.")
        continue

    try:
        with open(ruta, "r", encoding="utf-8-sig", newline="") as archivo:

            lector = csv.DictReader(archivo)

            print("COLUMNAS:")
            print(lector.fieldnames)

            print("\nPRIMEROS REGISTROS:")

            for i, registro in enumerate(lector):

                print(registro)

                if i == 2:
                    break

    except Exception as error:
        print("Error al leer el archivo:", error)

print("\n" + "=" * 60)
print(" EXPLORACION FINALIZADA")
print("=" * 60)
