 
# Sistema Inteligente de Análisis de Rutas de TransMilenio

## 1. Descripción del proyecto

Este proyecto desarrolla un sistema inteligente utilizando técnicas de inteligencia artificial y aprendizaje automático para analizar información del sistema de transporte público TransMilenio de Bogotá, Colombia.

El proyecto integra tres enfoques:

- **Búsqueda no informada:** implementación del algoritmo BFS (Breadth-First Search) para encontrar recorridos entre estaciones.
- **Aprendizaje supervisado:** entrenamiento de un árbol de decisión para clasificar operadores de transporte.
- **Aprendizaje no supervisado:** aplicación del algoritmo K-Means para agrupar rutas según sus características.

## 2. Objetivos

### Objetivo general

Desarrollar un sistema inteligente que permita analizar información de TransMilenio mediante algoritmos de búsqueda y técnicas de aprendizaje automático.

### Objetivos específicos

- Procesar información GTFS del sistema de transporte.
- Construir un grafo de estaciones y conexiones.
- Implementar búsqueda de rutas mediante BFS.
- Entrenar un modelo de clasificación supervisada.
- Aplicar técnicas de agrupamiento no supervisado.
- Evaluar los resultados mediante métricas y visualizaciones.

## 3. Fuentes de datos

El proyecto utiliza información del formato GTFS (General Transit Feed Specification), que contiene datos relacionados con rutas, viajes, operadores, estaciones y horarios del transporte público.

Entre los archivos utilizados se encuentran:

- `routes.txt`: información de las rutas.
- `trips.txt`: información de los viajes.
- `stops.txt`: estaciones y paradas.
- `stop_times.txt`: horarios y secuencias de paradas.
- `agency.txt`: información de los operadores.
- `calendar.txt`: calendarios de servicio.

Los archivos de gran tamaño, como `stop_times.txt` y `shapes.txt`, se mantienen fuera del repositorio mediante `.gitignore`.

## 4. Estructura del proyecto

```text
Sistema_Inteligente_TransMilenio/
│
├── datos/
│   ├── routes.txt
│   ├── trips.txt
│   ├── stops.txt
│   ├── agency.txt
│   ├── calendar.txt
│   └── dataset_entrenamiento.csv
│
├── aprendizaje_supervisado/
│   ├── preparar_dataset.py
│   ├── entrenar_modelo.py
│   ├── optimizar_modelo.py
│   ├── predecir_ruta.py
│   └── pruebas_modelo.py
│
├── aprendizaje_no_supervisado/
│   ├── preparar_datos.py
│   ├── entrenar_kmeans.py
│   ├── visualizar_clusters.py
│   ├── pruebas_modelo.py
│   ├── analizar_clusters.py
│   └── validar_resultados.py
│
├── resultados/
│   └── Resultados del aprendizaje supervisado
│
├── resultados_no_supervisados/
│   └── Resultados del aprendizaje no supervisado
│
├── main.py
├── inspeccionar_datos.py
├── inspeccionar_clases.py
├── README.md
└── .gitignore
```

## 5. Tecnologías utilizadas

- Python 3.13
- Visual Studio Code
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Joblib
- SQLite
- Git y GitHub

## 6. Aprendizaje supervisado

Se desarrolló un modelo de clasificación utilizando el algoritmo Árbol de Decisión (Decision Tree).

El objetivo fue clasificar los operadores de transporte a partir de características relacionadas con las rutas y los servicios.

### Características utilizadas

- Tipo de ruta.
- Cantidad de viajes.
- Cantidad de servicios.
- Tipo de código.
- Longitud del nombre.

La variable objetivo fue `operador`.

### Resultados

- Registros utilizados: 1.088.
- Algoritmo: Árbol de Decisión.
- Mejor configuración: criterio entropy y mínimo de dos registros por hoja.
- Exactitud en el conjunto de prueba: 83,49 %.
- F1 macro: 0,7615.

Estos resultados corresponden a la evaluación del conjunto de prueba del modelo optimizado.

## 7. Aprendizaje no supervisado

Se implementó el algoritmo K-Means para encontrar agrupaciones de rutas con características similares, sin utilizar etiquetas previas durante el entrenamiento.

### Preparación de los datos

Se utilizaron 1.100 registros y cinco características:

- `route_type`
- `cantidad_viajes`
- `cantidad_servicios`
- `tipo_codigo`
- `longitud_nombre`

La columna `operador` fue excluida del entrenamiento y utilizada posteriormente únicamente para interpretar la composición de los grupos.

### Algoritmo utilizado

K-Means con dos clusters, seleccionado después de comparar configuraciones entre K=2 y K=10 mediante el coeficiente de silueta y el método del codo.

### Resultados finales

| Indicador | Resultado |
|---|---:|
| Registros analizados | 1.100 |
| Número de clusters | 2 |
| Cluster 0 | 429 rutas |
| Cluster 1 | 671 rutas |
| Coeficiente de silueta | 0,2908 |
| Inercia | 2.896,43 |

### Interpretación

El primer grupo presenta un promedio de 44,72 viajes y 1,21 servicios por ruta.

El segundo grupo presenta un promedio de 239,54 viajes y 2,88 servicios por ruta.

Los resultados indican que el agrupamiento está relacionado principalmente con las diferencias en la cantidad de viajes y servicios.

El coeficiente de silueta evidencia una separación moderada-baja entre los grupos, por lo que los resultados deben interpretarse considerando que existe cierto solapamiento.

### Evaluación y visualización

Se realizaron las siguientes pruebas:

- Comparación de diferentes cantidades de clusters.
- Evaluación mediante coeficiente de silueta.
- Análisis del método del codo.
- Visualización de agrupaciones mediante PCA.
- Análisis de promedios y distribución de operadores.
- Validación de registros y asignación de grupos.

## 8. Instalación y ejecución

### Requisitos

Tener instalado Python y las siguientes bibliotecas:

```bash
pip install pandas numpy scikit-learn matplotlib joblib
```

### Ejecutar el sistema de búsqueda

```bash
python main.py
```

### Ejecutar el aprendizaje supervisado

Consultar los programas de la carpeta:

```text
aprendizaje_supervisado/
```

### Ejecutar el aprendizaje no supervisado

Ejecutar los archivos en el siguiente orden:

```bash
python aprendizaje_no_supervisado/preparar_datos.py

python aprendizaje_no_supervisado/entrenar_kmeans.py

python aprendizaje_no_supervisado/visualizar_clusters.py

python aprendizaje_no_supervisado/pruebas_modelo.py

python aprendizaje_no_supervisado/analizar_clusters.py

python aprendizaje_no_supervisado/validar_resultados.py
```

Los resultados se almacenan en:

```text
resultados_no_supervisados/
```

## 9. Repositorio

Código fuente y resultados del proyecto:

https://github.com/Inyersp/Sistema_Inteligente_TransMilenio

## 10. Conclusiones

El desarrollo permitió aplicar diferentes técnicas de inteligencia artificial al análisis de información del sistema de transporte TransMilenio.

La búsqueda BFS permitió trabajar con conexiones entre estaciones, mientras que el aprendizaje supervisado permitió desarrollar un modelo de clasificación de operadores.

Por otra parte, el algoritmo K-Means permitió identificar dos grupos de rutas con diferencias en sus características operativas, especialmente en la cantidad de viajes y servicios.

Finalmente, el proyecto permitió integrar procesamiento de datos, algoritmos de búsqueda, aprendizaje automático, evaluación de modelos y visualización de resultados utilizando Python.
