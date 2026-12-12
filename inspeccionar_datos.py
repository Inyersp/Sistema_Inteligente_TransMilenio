
import pandas as pd
import os

carpeta = "datos"

archivos = [
    "routes.txt",
    "trips.txt",
    "stops.txt",
    "agency.txt"
]

for archivo in archivos:

    ruta = os.path.join(carpeta, archivo)

    print("\n" + "=" * 50)
    print("ARCHIVO:", archivo)
    print("=" * 50)

    df = pd.read_csv(ruta)

    print("\nColumnas:")
    print(df.columns.tolist())

    print("\nPrimeros 5 registros:")
    print(df.head())

    print("\nCantidad de registros:")
    print(len(df))
