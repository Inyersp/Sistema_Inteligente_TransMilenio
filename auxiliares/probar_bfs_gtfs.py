
from busqueda_gtfs import buscar_ruta
from conocimiento_gtfs import estaciones


def buscar_estacion(nombre):
    for id_estacion, nombre_estacion in estaciones.items():

        if nombre.lower() in nombre_estacion.lower():
            return id_estacion, nombre_estacion

    return None


origen = buscar_estacion("Héroes")
destino = buscar_estacion("Museo Nacional")

if origen and destino:

    print("ORIGEN:", origen[1])
    print("DESTINO:", destino[1])

    ruta = buscar_ruta(origen[0], destino[0])

    if ruta:
        print("\nRUTA ENCONTRADA:")

        for numero, id_estacion in enumerate(ruta, start=1):
            print(numero, estaciones[id_estacion])

        print("\nTotal de estaciones:", len(ruta))
        print("Total de tramos:", len(ruta) - 1)

    else:
        print("\nNo se encontró una ruta.")

else:
    print("No se encontraron las estaciones.")
