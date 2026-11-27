
# ==========================================
# BUSQUEDA BFS CON DATOS GTFS
# ==========================================

from collections import deque

from conocimiento_gtfs import (
    conexiones,
    estaciones
)


def buscar_ruta(origen, destino):

    # Verificar existencia
    if origen not in estaciones:
        return None

    if destino not in estaciones:
        return None

    # Cola de caminos
    cola = deque([[origen]])

    # Estaciones visitadas
    visitados = {origen}

    while cola:

        camino = cola.popleft()

        estacion_actual = camino[-1]

        # Verificar destino
        if estacion_actual == destino:
            return camino

        # Explorar conexiones
        for vecino in conexiones.get(
            estacion_actual, []
        ):

            if vecino not in visitados:

                visitados.add(vecino)

                nuevo_camino = camino + [vecino]

                cola.append(nuevo_camino)

    return None
