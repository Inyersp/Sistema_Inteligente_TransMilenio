
from busqueda_gtfs import buscar_ruta
from conocimiento_gtfs import (
    conexiones,
    estaciones,
    rutas_conexion,
    ruta_valida
)


estaciones_disponibles = [
    estacion_id
    for estacion_id in estaciones
    if estacion_id in conexiones
]


def mostrar_separador():
    print("=" * 55)


def mostrar_encabezado():
    mostrar_separador()
    print("       SISTEMA INTELIGENTE DE TRANSMILENIO")
    print("          PLANIFICADOR DE RUTAS CON BFS")
    mostrar_separador()


def mostrar_estaciones():
    print("\nESTACIONES DISPONIBLES")
    mostrar_separador()

    for numero, estacion_id in enumerate(estaciones_disponibles, 1):
        print(f"{numero}. {estaciones[estacion_id]}")

    mostrar_separador()


def seleccionar_estacion(mensaje):
    while True:
        busqueda = input(mensaje).strip()

        if not busqueda:
            print("Debe ingresar una estación.")
            continue

        if busqueda.isdigit():
            numero = int(busqueda)

            if 1 <= numero <= len(estaciones_disponibles):
                return estaciones_disponibles[numero - 1]

            print("Número de estación fuera de rango.")
            continue

        coincidencias = [
            estacion_id
            for estacion_id in estaciones_disponibles
            if busqueda.lower() in estaciones[estacion_id].lower()
        ]

        if len(coincidencias) == 1:
            return coincidencias[0]

        if len(coincidencias) > 1:
            print("\nSe encontraron varias estaciones:")

            for numero, estacion_id in enumerate(coincidencias, 1):
                print(f"{numero}. {estaciones[estacion_id]}")

            while True:
                try:
                    opcion = int(input("Seleccione una estación: "))

                    if 1 <= opcion <= len(coincidencias):
                        return coincidencias[opcion - 1]

                    print(
                        f"Opción incorrecta. Seleccione entre 1 y "
                        f"{len(coincidencias)}."
                    )

                except ValueError:
                    print("Ingrese un número válido.")

        else:
            print("No se encontró ninguna estación con ese nombre.")
            print("Intente nuevamente.")


def mostrar_ruta(ruta):
    print("\n")
    mostrar_separador()
    print("              RESULTADO DE LA BUSQUEDA")
    mostrar_separador()

    print(f"\nORIGEN: {estaciones[ruta[0]]}")
    print(f"DESTINO: {estaciones[ruta[-1]]}")

    print("\nRUTA ENCONTRADA\n")

    for indice, estacion_id in enumerate(ruta):
        print(f"{indice + 1}. {estaciones[estacion_id]}")

        if indice < len(ruta) - 1:
            siguiente = ruta[indice + 1]
            clave = f"{estacion_id}|{siguiente}"
            servicios = rutas_conexion.get(clave, [])

            if servicios:
                print(f"   Servicios disponibles: {', '.join(servicios)}")
            else:
                print("   Servicios disponibles: No registrados")

            print("   |")
            print("   v")

    mostrar_separador()
    print("                 RESUMEN DEL RECORRIDO")
    mostrar_separador()

    print(f"Estaciones recorridas: {len(ruta)}")
    print(f"Conexiones realizadas: {len(ruta) - 1}")
    print("Algoritmo utilizado: Búsqueda en anchura (BFS)")
    print("Estado: Ruta encontrada")

    mostrar_separador()


def consultar_ruta():
    print("\nCONSULTAR UNA RUTA")
    mostrar_separador()

    origen = seleccionar_estacion(
        "\nIngrese el nombre o número de la estación de origen: "
    )

    destino = seleccionar_estacion(
        "Ingrese el nombre o número de la estación de destino: "
    )

    print("\nBuscando ruta...")
    ruta = buscar_ruta(origen, destino)

    if ruta is None:
        print("\nNo se encontró una ruta entre esas estaciones.")
        return

    if not ruta_valida(ruta):
        print("\nLa ruta encontrada no supera la validación.")
        return

    mostrar_ruta(ruta)


def main():
    mostrar_encabezado()

    while True:
        print("\nMENU PRINCIPAL")
        print("1. Buscar una ruta")
        print("2. Mostrar estaciones disponibles")
        print("3. Salir")

        opcion = input("\nSeleccione una opción: ").strip()

        if opcion == "1":
            consultar_ruta()

        elif opcion == "2":
            mostrar_estaciones()

        elif opcion == "3":
            print("\nGracias por utilizar el sistema.")
            break

        else:
            print("\nOpción inválida. Intente nuevamente.")


if __name__ == "__main__":
    main()
