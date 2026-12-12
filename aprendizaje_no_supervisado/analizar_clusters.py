
import pandas as pd

from pathlib import Path

# Rutas del proyecto
CARPETA_PROYECTO = Path(__file__).resolve().parent.parent

CARPETA_RESULTADOS = (
    CARPETA_PROYECTO / "resultados_no_supervisados"
)

RUTA_CLUSTERS = CARPETA_RESULTADOS / "rutas_agrupadas.csv"

RUTA_ORIGINAL = (
    CARPETA_PROYECTO / "datos" / "dataset_entrenamiento.csv"
)


def analizar_clusters():

    print("=" * 55)
    print("ANALISIS DE LOS GRUPOS DE TRANSMILENIO")
    print("=" * 55)

    # Cargar los resultados y el dataset original
    agrupaciones = pd.read_csv(RUTA_CLUSTERS)
    datos_originales = pd.read_csv(RUTA_ORIGINAL)

    # Comprobar que los registros coincidan
    if len(agrupaciones) != len(datos_originales):
        raise ValueError(
            "Los archivos tienen diferente cantidad de registros."
        )

    # Agregar operador solo para interpretar los grupos.
    # Esta columna NO fue utilizada para entrenar K-Means.
    agrupaciones["operador"] = datos_originales["operador"].values

    # Características numéricas para el análisis
    columnas = [
        "cantidad_viajes",
        "cantidad_servicios",
        "longitud_nombre"
    ]

    print("\n1. CANTIDAD DE RUTAS POR GRUPO")

    print(
        agrupaciones["cluster"]
        .value_counts()
        .sort_index()
    )

    print("\n2. PROMEDIO DE CARACTERISTICAS POR GRUPO")

    promedios = agrupaciones.groupby("cluster")[columnas].mean()

    print(promedios.round(2))

    print("\n3. DISTRIBUCION DE OPERADORES POR GRUPO")

    distribucion = pd.crosstab(
        agrupaciones["cluster"],
        agrupaciones["operador"]
    )

    print(distribucion)

    print("\n4. PORCENTAJES DE OPERADORES POR GRUPO")

    porcentajes = pd.crosstab(
        agrupaciones["cluster"],
        agrupaciones["operador"],
        normalize="index"
    ) * 100

    print(porcentajes.round(2))

    # Guardar los resultados
    promedios.to_csv(
        CARPETA_RESULTADOS / "promedios_clusters.csv"
    )

    distribucion.to_csv(
        CARPETA_RESULTADOS / "operadores_por_cluster.csv"
    )

    porcentajes.to_csv(
        CARPETA_RESULTADOS / "porcentajes_operadores.csv"
    )

    agrupaciones.to_csv(
        CARPETA_RESULTADOS / "analisis_completo_clusters.csv",
        index=False
    )

    print("\n5. ARCHIVOS GENERADOS")

    print("promedios_clusters.csv")
    print("operadores_por_cluster.csv")
    print("porcentajes_operadores.csv")
    print("analisis_completo_clusters.csv")

    print("\nANALISIS FINALIZADO")


if __name__ == "__main__":
    analizar_clusters()
