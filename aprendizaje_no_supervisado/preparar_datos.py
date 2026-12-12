
import pandas as pd
from pathlib import Path

# Rutas del proyecto
CARPETA_PROYECTO = Path(__file__).resolve().parent.parent
RUTA_DATASET = CARPETA_PROYECTO / "datos" / "dataset_entrenamiento.csv"
CARPETA_RESULTADOS = CARPETA_PROYECTO / "resultados_no_supervisados"

# Crear carpeta de resultados si no existe
CARPETA_RESULTADOS.mkdir(parents=True, exist_ok=True)

def preparar_datos():
    print("LECTURA DEL DATASET")

    # Cargar los datos
    datos = pd.read_csv(RUTA_DATASET)

    print(f"Registros originales: {len(datos)}")
    print("\nColumnas disponibles:")
    print(datos.columns.tolist())

    # Variables que utilizaremos para el agrupamiento
    columnas = [
        "route_type",
        "cantidad_viajes",
        "cantidad_servicios",
        "tipo_codigo",
        "longitud_nombre"
    ]

    # Comprobar que existan las columnas
    faltantes = [col for col in columnas if col not in datos.columns]

    if faltantes:
        raise ValueError(f"Faltan columnas en el dataset: {faltantes}")

    # Seleccionar características sin utilizar la etiqueta operador
    datos_modelo = datos[columnas].copy()

    # Eliminar registros incompletos
    datos_modelo = datos_modelo.dropna()

    # Guardar los datos preparados
    ruta_salida = CARPETA_RESULTADOS / "datos_preparados.csv"
    datos_modelo.to_csv(ruta_salida, index=False)

    print("\nPREPARACIÓN FINALIZADA")
    print(f"Registros preparados: {len(datos_modelo)}")
    print(f"Archivo generado: {ruta_salida}")

    print("\nPrimeros cinco registros:")
    print(datos_modelo.head())


if __name__ == "__main__":
    preparar_datos()
