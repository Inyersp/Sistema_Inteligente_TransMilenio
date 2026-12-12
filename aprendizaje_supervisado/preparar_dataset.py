
import pandas as pd
import os

print("=" * 60)
print("PREPARACION DEL DATASET - TRANSMILENIO")
print("=" * 60)

# 1. Cargar archivos GTFS
rutas = pd.read_csv(
    "datos/routes.txt",
    dtype={"route_id": str, "agency_id": str}
)

viajes = pd.read_csv(
    "datos/trips.txt",
    dtype={"route_id": str, "trip_id": str, "service_id": str}
)

agencias = pd.read_csv(
    "datos/agency.txt",
    dtype={"agency_id": str}
)

print("\nArchivos GTFS cargados correctamente.")

# 2. Calcular cantidad de viajes por ruta
estadisticas = viajes.groupby("route_id").agg(
    cantidad_viajes=("trip_id", "count"),
    cantidad_servicios=("service_id", "nunique")
).reset_index()

# 3. Unir informacion de rutas y viajes
dataset = rutas.merge(
    estadisticas,
    on="route_id",
    how="left"
)

# 4. Incorporar nombre del operador
dataset = dataset.merge(
    agencias[["agency_id", "agency_name"]],
    on="agency_id",
    how="left"
)

# 5. Crear variables predictoras
dataset["cantidad_viajes"] = (
    dataset["cantidad_viajes"].fillna(0)
)

dataset["cantidad_servicios"] = (
    dataset["cantidad_servicios"].fillna(0)
)

dataset["tipo_codigo"] = (
    dataset["route_short_name"]
    .astype(str)
    .str.extract(r"^([A-Za-z]+)", expand=False)
    .fillna("NUMERICO")
)

dataset["longitud_nombre"] = (
    dataset["route_long_name"].astype(str).str.len()
)

# 6. Seleccionar variables
columnas = [
    "route_type",
    "cantidad_viajes",
    "cantidad_servicios",
    "tipo_codigo",
    "longitud_nombre",
    "agency_name"
]

dataset = dataset[columnas].copy()

dataset = dataset.rename(
    columns={"agency_name": "operador"}
)

# 7. Limpiar registros
dataset = dataset.dropna(subset=["operador"])

# 8. Guardar dataset
os.makedirs("datos", exist_ok=True)

dataset.to_csv(
    "datos/dataset_entrenamiento.csv",
    index=False,
    encoding="utf-8-sig"
)

# 9. Mostrar resultados
print("\nDATASET GENERADO CORRECTAMENTE")

print("\nCantidad de registros:", len(dataset))

print("\nDistribucion por operador:")
print(dataset["operador"].value_counts())

print("\nPrimeros registros:")
print(dataset.head(10).to_string(index=False))

print("\nArchivo guardado en:")
print("datos/dataset_entrenamiento.csv")

print("\nPROCESO FINALIZADO")
