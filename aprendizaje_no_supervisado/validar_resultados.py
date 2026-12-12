
import pandas as pd
import joblib

from pathlib import Path
from sklearn.metrics import silhouette_score

# Rutas
CARPETA_PROYECTO = Path(__file__).resolve().parent.parent

CARPETA_RESULTADOS = (
    CARPETA_PROYECTO / "resultados_no_supervisados"
)

RUTA_DATOS = CARPETA_RESULTADOS / "datos_preparados.csv"
RUTA_AGRUPACIONES = CARPETA_RESULTADOS / "rutas_agrupadas.csv"
RUTA_MODELO = CARPETA_RESULTADOS / "modelo_kmeans.pkl"


def validar_resultados():

    print("=" * 55)
    print("PRUEBAS FINALES DEL MODELO NO SUPERVISADO")
    print("=" * 55)

    # Comprobar existencia de archivos
    archivos = [
        RUTA_DATOS,
        RUTA_AGRUPACIONES,
        RUTA_MODELO
    ]

    for archivo in archivos:
        if not archivo.exists():
            raise FileNotFoundError(
                f"No se encontro el archivo: {archivo}"
            )

    print("\nPRUEBA 1: Existencia de archivos")
    print("Correcta: todos los archivos existen.")

    # Cargar información
    datos = pd.read_csv(RUTA_DATOS)
    agrupaciones = pd.read_csv(RUTA_AGRUPACIONES)
    modelo = joblib.load(RUTA_MODELO)

    print("\nPRUEBA 2: Cantidad de registros")

    assert len(datos) == 1100
    assert len(agrupaciones) == 1100

    print(f"Registros preparados: {len(datos)}")
    print(f"Registros agrupados: {len(agrupaciones)}")
    print("Correcta: se analizaron los 1100 registros.")

    print("\nPRUEBA 3: Características utilizadas")

    columnas_esperadas = [
        "route_type",
        "cantidad_viajes",
        "cantidad_servicios",
        "tipo_codigo",
        "longitud_nombre"
    ]

    assert list(datos.columns) == columnas_esperadas

    print("Correcta: se utilizaron las cinco características.")
    print("La columna operador no se utilizo para entrenar.")

    print("\nPRUEBA 4: Numero de clusters")

    cantidad_clusters = modelo.named_steps[
        "kmeans"
    ].n_clusters

    assert cantidad_clusters == 2

    print(f"Clusters configurados: {cantidad_clusters}")
    print("Correcta: el modelo utiliza dos clusters.")

    print("\nPRUEBA 5: Asignacion de grupos")

    grupos = modelo.predict(datos)

    assert len(grupos) == len(datos)
    assert set(grupos) == {0, 1}

    print("Correcta: todas las rutas tienen un grupo asignado.")

    print("\nPRUEBA 6: Coeficiente de silueta")

    datos_transformados = modelo.named_steps[
        "preprocesamiento"
    ].transform(datos)

    silueta = silhouette_score(
        datos_transformados,
        grupos
    )

    print(f"Coeficiente de silueta: {silueta:.4f}")

    print("\nPRUEBA 7: Distribucion de grupos")

    distribucion = pd.Series(grupos).value_counts().sort_index()

    print(distribucion)

    assert distribucion.sum() == 1100

    print("\nTODAS LAS PRUEBAS FINALIZARON CORRECTAMENTE.")

    # Guardar informe de pruebas
    ruta_informe = CARPETA_RESULTADOS / "pruebas_finales.txt"

    with open(ruta_informe, "w", encoding="utf-8") as archivo:
        archivo.write("PRUEBAS FINALES DEL MODELO K-MEANS\n")
        archivo.write("=" * 45 + "\n")
        archivo.write("Registros analizados: 1100\n")
        archivo.write("Numero de clusters: 2\n")
        archivo.write(f"Coeficiente de silueta: {silueta:.4f}\n")
        archivo.write("\nDistribucion de grupos:\n")
        archivo.write(distribucion.to_string())
        archivo.write("\n\nTodas las pruebas finalizaron correctamente.\n")

    print(f"\nInforme guardado en: {ruta_informe}")


if __name__ == "__main__":
    validar_resultados()
