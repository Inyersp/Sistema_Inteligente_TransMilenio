
# ==========================================
# SISTEMA INTELIGENTE DE TRANSMILENIO
# ALGORITMO BFS
# ==========================================

from collections import deque
from conocimiento import conexiones


def buscar_ruta(origen, destino):

    # Verificar que las estaciones existan
    if origen not in conexiones or destino not in conexiones:
        return None

    # Crear una cola para realizar la busqueda
    cola = deque([[origen]])

    # Registrar estaciones visitadas
    visitados = set()

    while cola:

        # Extraer el primer camino de la cola
        camino = cola.popleft()

        # Obtener la ultima estacion del camino
        estacion_actual = camino[-1]

        # Comprobar si llegamos al destino
        if estacion_actual == destino:
            return camino

        # Evitar visitar estaciones repetidas
        if estacion_actual not in visitados:

            visitados.add(estacion_actual)

            # Explorar estaciones conectadas
            for vecino in conexiones[estacion_actual]:

                if vecino not in visitados:

                    nuevo_camino = camino + [vecino]

                    cola.append(nuevo_camino)

    # Si no existe una ruta
    return None
