
import pandas as pd
import joblib

from pathlib import Path
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.cluster import KMeans
from sklearn.pipeline import Pipeline
from sklearn.metrics import silhouette_score


# ==========================================
# CONFIGURACION DE RUTAS
# ==========================================

CARPETA_PROYECTO = Path(__file__).resolve().parent.parent

CARPETA_RESULTADOS = (
    CARPETA_PROYECTO / "resultados_no_supervisados"
)

RUTA_DATOS = CARPETA_RESULTADOS / "datos_preparados.csv"


# ==========================================
# ENTRENAMIENTO DEL MODELO K-MEANS
# ==========================================

def entrenar_modelo():

    print("=" * 50)
    print("ENTRENAMIENTO DEL MODELO K-MEANS")
    print("=" * 50)

    # Comprobar que existe el dataset
    if not RUTA_DATOS.exists():
        raise FileNotFoundError(
            f"No se encontro el archivo: {RUTA_DATOS}"
        )

    # Cargar los datos preparados
    datos = pd.read_csv(RUTA_DATOS)

    print(f"\nRegistros cargados: {len(datos)}")

    # ==========================================
    # SELECCION DE CARACTERISTICAS
    # ==========================================

    columnas_numericas = [
        "cantidad_viajes",
        "cantidad_servicios",
        "longitud_nombre"
    ]

    columnas_categoricas = [
        "route_type",
        "tipo_codigo"
    ]

    # ==========================================
    # PREPROCESAMIENTO
    # ==========================================

    preprocesamiento = ColumnTransformer(
        transformers=[
            (
                "numericas",
                StandardScaler(),
                columnas_numericas
            ),
            (
                "categoricas",
                OneHotEncoder(handle_unknown="ignore"),
                columnas_categoricas
            )
        ]
    )

    # ==========================================
    # CREACION DEL MODELO
    # ==========================================

    modelo = Pipeline(
        steps=[
            (
                "preprocesamiento",
                preprocesamiento
            ),
            (
                "kmeans",
                KMeans(
                    n_clusters=2,
                    random_state=42,
                    n_init=10
                )
            )
        ]
    )

    # ==========================================
    # ENTRENAMIENTO
    # ==========================================

    modelo.fit(datos)

    # Obtener los grupos asignados
    grupos = modelo.predict(datos)

    # Transformar los datos
    datos_transformados = modelo.named_steps[
        "preprocesamiento"
    ].transform(datos)

    # ==========================================
    # EVALUACION DEL MODELO
    # ==========================================

    silueta = silhouette_score(
        datos_transformados,
        grupos
    )

    inercia = modelo.named_steps[
        "kmeans"
    ].inertia_

    # ==========================================
    # GUARDAR RESULTADOS
    # ==========================================

    datos_resultados = datos.copy()
    datos_resultados["cluster"] = grupos

    ruta_csv = (
        CARPETA_RESULTADOS / "rutas_agrupadas.csv"
    )

    datos_resultados.to_csv(
        ruta_csv,
        index=False
    )

    ruta_modelo = (
        CARPETA_RESULTADOS / "modelo_kmeans.pkl"
    )

    joblib.dump(modelo, ruta_modelo)

    # ==========================================
    # MOSTRAR RESULTADOS
    # ==========================================

    print("\nMODELO ENTRENADO CORRECTAMENTE")

    print("\nConfiguracion:")
    print("Algoritmo: K-Means")
    print("Numero de clusters: 2")
    print("Caracteristicas utilizadas: 5")

    print("\nCantidad de rutas por grupo:")

    print(
        datos_resultados["cluster"]
        .value_counts()
        .sort_index()
    )

    print(f"\nCoeficiente de silueta: {silueta:.4f}")
    print(f"Inercia: {inercia:.2f}")

    print("\nArchivos generados:")
    print(ruta_csv)
    print(ruta_modelo)

    print("\nENTRENAMIENTO FINALIZADO")


# ==========================================
# EJECUCION PRINCIPAL
# ==========================================

if __name__ == "__main__":
    entrenar_modelo()
