
import json

# Cargar el grafo actualizado

with open(
    "grafo_transmilenio.json",
    "r",
    encoding="utf-8"
) as archivo:

    datos = json.load(archivo)


estaciones = datos["estaciones"]
conexiones = datos["conexiones"]
rutas = datos["rutas_conexion"]


print("=" * 60)
print(" VERIFICACION DEL NUEVO GRAFO GTFS")
print("=" * 60)

print("\nTOTAL DE ELEMENTOS")

print("Estaciones registradas:", len(estaciones))
print("Nodos conectados:", len(conexiones))
print("Conexiones con servicios:", len(rutas))


# Mostrar conexiones de algunas estaciones conocidas

busquedas = [
    "Portal Norte",
    "Calle 100",
    "Héroes",
    "Museo Nacional",
    "Avenida Jiménez"
]

print("\nCONEXIONES DE ESTACIONES DE INTERES")

for termino in busquedas:

    print("\nEstacion:", termino)

    encontradas = [
        (identificador, nombre)
        for identificador, nombre in estaciones.items()
        if termino.lower() in nombre.lower()
    ]

    if not encontradas:

        print("No encontrada.")

        continue

    for identificador, nombre in encontradas[:3]:

        print("ID:", identificador)
        print("Nombre:", nombre)

        destinos = conexiones.get(identificador, [])

        if not destinos:

            print("Sin conexiones registradas.")

        for destino in destinos[:10]:

            nombre_destino = estaciones.get(
                destino,
                "Nombre desconocido"
            )

            clave = identificador + "|" + destino

            servicios = rutas.get(clave, [])

            print(
                " ->",
                nombre_destino,
                "| Servicios:",
                ", ".join(servicios)
            )


print("\nVERIFICACION FINALIZADA")
