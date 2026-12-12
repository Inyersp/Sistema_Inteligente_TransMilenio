
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.cluster import KMeans
from sklearn.pipeline import Pipeline
from sklearn.metrics import silhouette_score

# Rutas del proyecto
CARPETA_PROYECTO = Path(__file__).resolve().parent.parent
CARPETA_RESULTADOS = CARPETA_PROYECTO / "resultados_no_supervisados"

RUTA_DATOS = CARPETA_RESULTADOS / "datos_preparados.csv"

def analizar_clusters():

    print("ANALISIS DEL NUMERO DE CLUSTERS")

    datos = pd.read_csv(RUTA_DATOS)

    columnas_numericas = [
        "cantidad_viajes",
        "cantidad_servicios",
        "longitud_nombre"
    ]

    columnas_categoricas = [
        "route_type",
        "tipo_codigo"
    ]

    preprocesamiento = ColumnTransformer(
        transformers=[
            ("numericas", StandardScaler(), columnas_numericas),
            ("categoricas", OneHotEncoder(handle_unknown="ignore"),
             columnas_categoricas)
        ]
    )

    transformador = preprocesamiento.fit_transform(datos)

    valores_k = range(2, 11)

    inercias = []
    siluetas = []

    for k in valores_k:

        modelo = KMeans(
            n_clusters=k,
            random_state=42,
            n_init=10
        )

        grupos = modelo.fit_predict(transformador)

        inercias.append(modelo.inertia_)

        silueta = silhouette_score(
            transformador,
            grupos
        )

        siluetas.append(silueta)

        print(
            f"K={k} | Inercia={modelo.inertia_:.2f} "
            f"| Silueta={silueta:.4f}"
        )

    # Grafica del metodo del codo
    plt.figure(figsize=(9, 5))
    plt.plot(list(valores_k), inercias, marker="o")
    plt.title("Metodo del codo - K-Means")
    plt.xlabel("Numero de clusters (K)")
    plt.ylabel("Inercia")
    plt.xticks(list(valores_k))
    plt.grid(True)

    plt.savefig(
        CARPETA_RESULTADOS / "metodo_codo.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

    # Grafica del coeficiente de silueta
    plt.figure(figsize=(9, 5))
    plt.plot(list(valores_k), siluetas, marker="o")
    plt.title("Coeficiente de silueta por numero de clusters")
    plt.xlabel("Numero de clusters (K)")
    plt.ylabel("Coeficiente de silueta")
    plt.xticks(list(valores_k))
    plt.grid(True)

    plt.savefig(
        CARPETA_RESULTADOS / "coeficiente_silueta.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

    # Guardar resultados de la comparacion
    comparacion = pd.DataFrame({
        "numero_clusters": list(valores_k),
        "inercia": inercias,
        "coeficiente_silueta": siluetas
    })

    comparacion.to_csv(
        CARPETA_RESULTADOS / "comparacion_clusters.csv",
        index=False
    )

    print("\nANALISIS FINALIZADO")
    print(comparacion.to_string(index=False))


if __name__ == "__main__":
    analizar_clusters()
