# Sistema Inteligente de Planificación de Rutas para TransMilenio

## Descripción

Aplicación desarrollada en Python que utiliza el algoritmo de búsqueda en anchura (BFS) para encontrar recorridos entre estaciones de TransMilenio de Bogotá.

El sistema utiliza información GTFS para construir un grafo de conexiones entre estaciones y permite consultar rutas mediante una interfaz de consola.

## Objetivo

Implementar un sistema de planificación de rutas mediante técnicas de búsqueda en grafos, facilitando la consulta de recorridos entre estaciones.

## Tecnologías utilizadas

- Python 3.13
- Visual Studio Code
- SQLite
- JSON
- Datos GTFS
- Algoritmo BFS
- Biblioteca unittest

## Estructura del proyecto

```text
Sistema_Inteligente_TransMilenio/
│
├── datos/
├── auxiliares/
├── prototipo/
│
├── construir_grafo.py
├── conocimiento_gtfs.py
├── busqueda_gtfs.py
├── main.py
├── pruebas_gtfs.py
├── grafo_transmilenio.json
└── README.md
```

## Instalación y ejecución

### Requisitos

- Python 3.13 instalado.
- Visual Studio Code.
- Archivos de datos GTFS del proyecto.

### Ejecutar el sistema

Desde la terminal, ubicada en la carpeta principal del proyecto, ejecutar:

```bash
python main.py
```

### Ejecutar las pruebas

```bash
python pruebas_gtfs.py
```

## Funcionamiento

1. El usuario selecciona una estación de origen.
2. Selecciona una estación de destino.
3. El algoritmo BFS busca un recorrido en el grafo.
4. El sistema muestra las estaciones del recorrido.
5. Se presentan los servicios registrados para cada conexión.

## Resultados de las pruebas

El sistema cuenta con siete pruebas automáticas que verifican la búsqueda de rutas, la validación de conexiones, las estaciones inexistentes y las estaciones sin conexiones.

**Resultado obtenido: 7 pruebas aprobadas.**

## Limitaciones

La versión actual trabaja con un grafo que contiene 144 nodos con conexiones y 773 conexiones dirigidas únicas. Por tanto, no representa todavía la totalidad de la red.

El algoritmo BFS encuentra un recorrido con el menor número de conexiones del grafo, pero no calcula el menor tiempo de viaje ni optimiza los transbordos.

## Autor

Proyecto académico desarrollado como ejercicio de aplicación de algoritmos de búsqueda e inteligencia artificial.
