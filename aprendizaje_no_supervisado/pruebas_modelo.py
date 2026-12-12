
import pandas as pd
import matplotlib.pyplot as plt
import joblib

from pathlib import Path
from sklearn.decomposition import PCA

# Rutas del proyecto
CARPETA_PROYECTO = Path(__file__).resolve().parent.parent
CARPETA_RESULTADOS = CARPETA_PROYECTO / "resultados_no_supervisados"

RUTA_DATOS = CARPETA_RESULTADOS / "datos_preparados.csv"
RUTA_MODELO = CARPETA_RESULTADOS / "modelo_kmeans.pkl"

def probar_modelo():

    print("VISUALIZACION Y PRUEBAS DEL MODELO")

    # Cargar los datos y el modelo
    datos = pd.read_csv(RUTA_DATOS)
    modelo = joblib.load(RUTA_MODELO)

    # Transformar los datos con el preprocesamiento entrenado
    datos_transformados = modelo.named_steps[
        "preprocesamiento"
    ].transform(datos)

    # Obtener los grupos del modelo
    grupos = modelo.predict(datos)

    # Reducir las dimensiones a dos componentes
    pca = PCA(n_components=2, random_state=42)
    datos_pca = pca.fit_transform(datos_transformados)

    # Crear tabla de resultados
    resultados = pd.DataFrame({
        "componente_1": datos_pca[:, 0],
        "componente_2": datos_pca[:, 1],
        "cluster": grupos
    })

    # Graficar los grupos
    plt.figure(figsize=(10, 6))

    for cluster in sorted(resultados["cluster"].unique()):

        subconjunto = resultados[
            resultados["cluster"] == cluster
        ]

        plt.scatter(
            subconjunto["componente_1"],
            subconjunto["componente_2"],
            label=f"Cluster {cluster}",
            alpha=0.6
        )

    plt.title("Agrupamiento de rutas de TransMilenio con K-Means")
    plt.xlabel("Componente principal 1")
    plt.ylabel("Componente principal 2")
    plt.legend()
    plt.grid(True)

    plt.savefig(
        CARPETA_RESULTADOS / "visualizacion_clusters.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

    # Mostrar cantidad de rutas por grupo
    print("\nCANTIDAD DE RUTAS POR GRUPO")

    print(
        pd.Series(grupos)
        .value_counts()
        .sort_index()
    )

    print("\nVARIANZA EXPLICADA POR PCA")

    print(
        f"Componente 1: {pca.explained_variance_ratio_[0]:.4f}"
    )

    print(
        f"Componente 2: {pca.explained_variance_ratio_[1]:.4f}"
    )

    print("\nPRUEBA FINALIZADA")
    print("Grafica guardada correctamente.")


if __name__ == "__main__":
    probar_modelo()
