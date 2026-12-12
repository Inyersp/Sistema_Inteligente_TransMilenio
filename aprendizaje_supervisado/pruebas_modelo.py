
import os
import joblib
import pandas as pd

from sklearn.metrics import accuracy_score, classification_report


# ==========================================
# 1. CONFIGURACIÓN
# ==========================================

RUTA_MODELO = "resultados/modelo_transmilenio.pkl"
RUTA_DATASET = "datos/dataset_entrenamiento.csv"
RUTA_INFORME = "resultados/pruebas_modelo.txt"

print("\n======================================")
print(" PRUEBAS DEL MODELO TRANSMILENIO")
print("======================================")

# ==========================================
# 2. VERIFICAR ARCHIVOS
# ==========================================

if not os.path.exists(RUTA_MODELO):
    raise FileNotFoundError("No se encontró el modelo entrenado.")

if not os.path.exists(RUTA_DATASET):
    raise FileNotFoundError("No se encontró el dataset.")

# ==========================================
# 3. CARGAR MODELO Y DATOS
# ==========================================

modelo = joblib.load(RUTA_MODELO)
df = pd.read_csv(RUTA_DATASET)

variables = [
    "route_type",
    "cantidad_viajes",
    "cantidad_servicios",
    "tipo_codigo",
    "longitud_nombre"
]

objetivo = "operador"

df = df.dropna(subset=variables + [objetivo])

conteo = df[objetivo].value_counts()
clases_validas = conteo[conteo >= 10].index

df = df[df[objetivo].isin(clases_validas)]

X = df[variables]
y = df[objetivo]

# ==========================================
# 4. REALIZAR PREDICCIONES
# ==========================================

predicciones = modelo.predict(X)

exactitud = accuracy_score(y, predicciones)

reporte = classification_report(
    y,
    predicciones,
    zero_division=0
)

print("\nModelo cargado correctamente.")
print("Registros evaluados:", len(df))
print(f"Exactitud sobre el dataset: {exactitud * 100:.2f}%")

print("\nReporte de clasificación:")
print(reporte)

# ==========================================
# 5. PRUEBAS DE ENTRADA
# ==========================================

casos_prueba = pd.DataFrame([
    {
        "route_type": 3,
        "cantidad_viajes": 500,
        "cantidad_servicios": 10,
        "tipo_codigo": "B",
        "longitud_nombre": 25
    },
    {
        "route_type": 3,
        "cantidad_viajes": 100,
        "cantidad_servicios": 5,
        "tipo_codigo": "C",
        "longitud_nombre": 30
    },
    {
        "route_type": 3,
        "cantidad_viajes": 1000,
        "cantidad_servicios": 20,
        "tipo_codigo": "F",
        "longitud_nombre": 40
    }
])

print("\n======================================")
print(" PRUEBAS CON DATOS DE EJEMPLO")
print("======================================")

resultados_prueba = modelo.predict(casos_prueba)

for i, resultado in enumerate(resultados_prueba):
    print(f"Prueba {i + 1}: {resultado}")

# ==========================================
# 6. GUARDAR INFORME
# ==========================================

os.makedirs("resultados", exist_ok=True)

with open(RUTA_INFORME, "w", encoding="utf-8") as archivo:
    archivo.write("INFORME DE PRUEBAS DEL MODELO\n")
    archivo.write("=============================\n\n")

    archivo.write(f"Registros evaluados: {len(df)}\n")
    archivo.write(f"Exactitud: {exactitud * 100:.2f}%\n\n")

    archivo.write("REPORTE DE CLASIFICACIÓN\n")
    archivo.write(reporte)

    archivo.write("\n\nPRUEBAS CON DATOS DE EJEMPLO\n")

    for i, resultado in enumerate(resultados_prueba):
        archivo.write(f"Prueba {i + 1}: {resultado}\n")

print("\nInforme guardado correctamente:")
print(RUTA_INFORME)

print("\nPruebas finalizadas.")
