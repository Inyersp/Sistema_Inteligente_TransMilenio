
import joblib
import pandas as pd
import os

# Cargar el modelo entrenado
RUTA_MODELO = "resultados/modelo_transmilenio.pkl"

if not os.path.exists(RUTA_MODELO):
    raise FileNotFoundError(
        "No se encontró el modelo. "
        "Ejecuta primero optimizar_modelo.py"
    )

modelo = joblib.load(RUTA_MODELO)

print("\n====================================")
print(" SISTEMA DE PREDICCIÓN TRANSMILENIO")
print("====================================")

print("\nOperadores que puede reconocer el modelo:")
for operador in modelo.classes_:
    print("-", operador)

print("\nIntroduce los datos de la ruta:\n")

try:
    route_type = int(input("Tipo de ruta (valor GTFS): "))
    cantidad_viajes = int(input("Cantidad de viajes: "))
    cantidad_servicios = int(input("Cantidad de servicios: "))
    tipo_codigo = input(
        "Prefijo del código de ruta (ej. B, C, F, NUMERICO): "
    ).strip().upper()
    longitud_nombre = int(
        input("Longitud del nombre de la ruta: ")
    )

    datos = pd.DataFrame([{
        "route_type": route_type,
        "cantidad_viajes": cantidad_viajes,
        "cantidad_servicios": cantidad_servicios,
        "tipo_codigo": tipo_codigo,
        "longitud_nombre": longitud_nombre
    }])

    prediccion = modelo.predict(datos)[0]

    print("\n====================================")
    print(" RESULTADO DE LA PREDICCIÓN")
    print("====================================")
    print("Operador estimado:", prediccion)

    probabilidades = modelo.predict_proba(datos)[0]

    print("\nProbabilidades por operador:")

    for operador, probabilidad in zip(
        modelo.classes_, probabilidades
    ):
        print(f"{operador}: {probabilidad * 100:.2f}%")

except ValueError:
    print("\nError: introduce valores numéricos válidos.")
