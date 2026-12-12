# Sistema Inteligente de TransMilenio mediante Aprendizaje Supervisado

## 1. Descripción del proyecto

Este proyecto tiene como objetivo desarrollar un sistema inteligente capaz de clasificar rutas del sistema de transporte público de Bogotá mediante técnicas de aprendizaje automático supervisado.

Para su desarrollo se utilizan archivos de datos GTFS de TransMilenio y el lenguaje de programación Python. Se implementa un algoritmo de clasificación basado en Árboles de Decisión (*Decision Tree*), con el propósito de identificar el operador al que podría pertenecer una ruta según sus características.

El proyecto también cuenta con un sistema de búsqueda de rutas mediante el algoritmo BFS desarrollado previamente.

## 2. Objetivo general

Desarrollar un modelo de aprendizaje supervisado que permita clasificar rutas del sistema TransMilenio utilizando información estructurada de los archivos GTFS.

## 3. Fuentes de datos

Se utilizan archivos GTFS que contienen información del sistema de transporte.

Los principales archivos utilizados son:

- `routes.txt`: información de las rutas.
- `trips.txt`: información de los viajes.
- `stops.txt`: información de las estaciones y paradas.
- `agency.txt`: información de los operadores.

A partir de estos archivos se construye un dataset de entrenamiento con 1.100 registros.

## 4. Tecnologías y herramientas

- Python 3.13.
- Visual Studio Code.
- Pandas.
- NumPy.
- Scikit-learn.
- Matplotlib.
- Joblib.
- Archivos GTFS.
- SQLite.

## 5. Preparación del dataset

Se desarrolla un proceso de extracción y transformación de datos para construir el dataset utilizado por el modelo.

Las variables utilizadas son:

- `route_type`: tipo de ruta según GTFS.
- `cantidad_viajes`: cantidad de viajes asociados a la ruta.
- `cantidad_servicios`: cantidad de servicios asociados.
- `tipo_codigo`: prefijo del código de la ruta.
- `longitud_nombre`: longitud del nombre de la ruta.

La variable objetivo es `operador`, que representa el operador al que pertenece cada ruta.

El dataset final contiene 1.100 registros. Para el entrenamiento se utilizan 1.088 registros correspondientes a cuatro clases con suficientes ejemplos.

## 6. Modelo de aprendizaje supervisado

Se utiliza un algoritmo de Árbol de Decisión (`DecisionTreeClassifier`).

El modelo se desarrolla mediante un pipeline que incorpora:

- Preprocesamiento de variables categóricas.
- Codificación mediante `OneHotEncoder`.
- Integración de variables numéricas.
- Clasificación mediante Árboles de Decisión.

Posteriormente, se utiliza `GridSearchCV` para buscar los mejores hiperparámetros mediante validación cruzada de cinco particiones.

Los mejores parámetros encontrados fueron:

- Criterio: `entropy`.
- Profundidad máxima: `None`.
- Mínimo de muestras por hoja: `2`.

## 7. Resultados obtenidos

Después de optimizar el modelo, se obtuvieron los siguientes resultados sobre el conjunto de prueba:

| Métrica | Resultado |
|---|---:|
| Exactitud (Accuracy) | 83,49 % |
| F1 macro | 0,7615 |
| Registros de entrenamiento | 870 |
| Registros de prueba | 218 |

La evaluación muestra que el modelo puede identificar patrones asociados a los operadores del sistema de transporte.

La exactitud de 92,37 % obtenida al evaluar los 1.088 registros completos corresponde a una comprobación sobre datos que también participaron en el entrenamiento, por lo que no se utiliza como medida principal de rendimiento.

## 8. Estructura del proyecto

```text
Sistema_Inteligente_TransMilenio/
│
├── aprendizaje_supervisado/
│   ├── preparar_dataset.py
│   ├── entrenar_modelo.py
│   ├── optimizar_modelo.py
│   ├── predecir_ruta.py
│   └── pruebas_modelo.py
│
├── datos/
│   ├── routes.txt
│   ├── trips.txt
│   ├── stops.txt
│   ├── agency.txt
│   └── dataset_entrenamiento.csv
│
├── resultados/
│   ├── arbol_decision.png
│   ├── matriz_confusion.png
│   ├── matriz_confusion_optimizada.png
│   ├── metricas.txt
│   ├── metricas_optimizadas.txt
│   ├── modelo_transmilenio.pkl
│   └── pruebas_modelo.txt
│
├── main.py
├── README.md
└── otros archivos del proyecto BFS
```

## 9. Instalación de dependencias

Se recomienda utilizar Python 3.13.

Instalar las bibliotecas necesarias mediante:

```bash
pip install pandas numpy scikit-learn matplotlib joblib
```

## 10. Ejecución del proyecto

Ejecutar los siguientes comandos desde la carpeta principal:

Preparar el dataset:

```bash
python aprendizaje_supervisado/preparar_dataset.py
```

Entrenar el modelo inicial:

```bash
python aprendizaje_supervisado/entrenar_modelo.py
```

Optimizar el modelo:

```bash
python aprendizaje_supervisado/optimizar_modelo.py
```

Realizar predicciones:

```bash
python aprendizaje_supervisado/predecir_ruta.py
```

Ejecutar las pruebas:

```bash
python aprendizaje_supervisado/pruebas_modelo.py
```

## 11. Limitaciones del modelo

El modelo actual clasifica únicamente cuatro operadores:

- Transmilenio-Alimentadores.
- Transmilenio-Dual.
- Transmilenio-Troncal.
- Zonal-Urbano.

Las otras tres categorías originales no se incluyen en el entrenamiento debido a la cantidad reducida de registros disponibles.

Los resultados corresponden a un ejercicio académico y no garantizan la clasificación correcta de todas las rutas del sistema en condiciones reales.

## 12. Conclusiones

El desarrollo permitió aplicar técnicas de aprendizaje automático supervisado a información del sistema de transporte público de Bogotá.

Mediante el uso de Python y Scikit-learn se construyó un modelo de clasificación basado en Árboles de Decisión, se optimizaron sus parámetros y se realizaron pruebas de predicción.

El modelo optimizado alcanzó una exactitud del 83,49 % sobre los datos de prueba, demostrando la utilidad de las técnicas de aprendizaje supervisado para analizar y clasificar información del transporte público.

## 13. Enlaces del proyecto

- Repositorio GitHub: pendiente de publicación.
- Video de sustentación: pendiente de publicación.
- Mapa conceptual: pendiente de elaboración.
