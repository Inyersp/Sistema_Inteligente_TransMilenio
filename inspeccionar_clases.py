
import pandas as pd

# Leer archivos GTFS
rutas = pd.read_csv("datos/routes.txt", dtype=str)
agencias = pd.read_csv("datos/agency.txt", dtype=str)
viajes = pd.read_csv("datos/trips.txt", dtype=str)

# Relacionar rutas con operadores
datos = rutas.merge(
    agencias[["agency_id", "agency_name"]],
    on="agency_id",
    how="left"
)

# Contar viajes por ruta
conteo_viajes = viajes.groupby("route_id").size()

datos["cantidad_viajes"] = (
    datos["route_id"].map(conteo_viajes).fillna(0)
)

# Mostrar operadores
print("\nOPERADORES ENCONTRADOS:")
print(agencias[["agency_id", "agency_name"]].to_string(index=False))

# Mostrar cantidad de rutas por operador
print("\nCANTIDAD DE RUTAS POR OPERADOR:")
print(datos["agency_name"].value_counts().to_string())

# Mostrar distribución de viajes
print("\nMUESTRA DE DATOS:")
print(datos[
    ["route_short_name", "route_long_name",
     "route_type", "agency_name", "cantidad_viajes"]
].head(15).to_string(index=False))

print("\nTOTAL DE RUTAS:", len(datos))
