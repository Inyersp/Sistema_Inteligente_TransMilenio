
from conocimiento_gtfs import rutas_conexion

print("======================================")
print(" ESTRUCTURA DE RUTAS_CONEXION")
print("======================================")

print("Tipo de dato:", type(rutas_conexion))
print("Total de conexiones:", len(rutas_conexion))

print("\nPRIMERAS 5 CONEXIONES:")

for clave, servicios in list(rutas_conexion.items())[:5]:

    print("\nClave:", clave)
    print("Servicios:", servicios)

print("\n======================================")
print(" FIN DE LA INSPECCION")
print("======================================")
