
import pandas as pd
import os
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

print("=" * 60)
print("ENTRENAMIENTO DEL MODELO DE APRENDIZAJE SUPERVISADO")
print("=" * 60)

# 1. Cargar dataset
datos = pd.read_csv(
    "datos/dataset_entrenamiento.csv"
)

# 2. Identificar categorias con suficientes registros
conteo = datos["operador"].value_counts()

categorias_validas = conteo[conteo >= 10].index

datos = datos[
    datos["operador"].isin(categorias_validas)
].copy()

print("\nCategorias utilizadas:")
print(datos["operador"].value_counts())

print("\nRegistros para entrenamiento y prueba:", len(datos))

# 3. Separar variables predictoras y objetivo
X = datos[
    [
        "route_type",
        "cantidad_viajes",
        "cantidad_servicios",
        "tipo_codigo",
        "longitud_nombre"
    ]
]

y = datos["operador"]

# 4. Definir variables categoricas y numericas
categoricas = ["route_type", "tipo_codigo"]

numericas = [
    "cantidad_viajes",
    "cantidad_servicios",
    "longitud_nombre"
]

# 5. Preparar procesamiento de variables
preprocesamiento = ColumnTransformer(
    transformers=[
        (
            "categoricas",
            OneHotEncoder(handle_unknown="ignore"),
            categoricas
        ),
        (
            "numericas",
            "passthrough",
            numericas
        )
    ]
)

# 6. Crear el modelo
arbol = DecisionTreeClassifier(
    criterion="gini",
    max_depth=5,
    min_samples_leaf=3,
    class_weight="balanced",
    random_state=42
)

modelo = Pipeline(
    steps=[
        ("preprocesamiento", preprocesamiento),
        ("clasificador", arbol)
    ]
)

# 7. Dividir los datos: 80% entrenamiento, 20% prueba
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nDatos de entrenamiento:", len(X_train))
print("Datos de prueba:", len(X_test))

# 8. Entrenar el modelo
print("\nEntrenando modelo...")

modelo.fit(X_train, y_train)

print("Entrenamiento finalizado.")

# 9. Realizar predicciones
predicciones = modelo.predict(X_test)

# 10. Evaluar el modelo
accuracy = accuracy_score(y_test, predicciones)

print("\n" + "=" * 60)
print("RESULTADOS DE EVALUACION")
print("=" * 60)

print(f"\nExactitud (Accuracy): {accuracy:.4f}")
print(f"Porcentaje de aciertos: {accuracy * 100:.2f}%")

print("\nReporte de clasificacion:")

reporte = classification_report(
    y_test,
    predicciones,
    zero_division=0
)

print(reporte)

# 11. Generar matriz de confusion
os.makedirs("resultados", exist_ok=True)

matriz = confusion_matrix(
    y_test,
    predicciones,
    labels=modelo.classes_
)

visualizacion = ConfusionMatrixDisplay(
    confusion_matrix=matriz,
    display_labels=modelo.classes_
)

visualizacion.plot(
    cmap="Blues",
    xticks_rotation=45
)

plt.title("Matriz de confusion - TransMilenio")
plt.tight_layout()

plt.savefig(
    "resultados/matriz_confusion.png",
    dpi=300
)

plt.close()

# 12. Generar arbol de decision
nombres_variables = (
    modelo.named_steps["preprocesamiento"]
    .get_feature_names_out()
)

plt.figure(figsize=(22, 12))

plot_tree(
    modelo.named_steps["clasificador"],
    feature_names=nombres_variables,
    class_names=modelo.classes_,
    filled=True,
    rounded=True,
    fontsize=8
)

plt.title("Arbol de decision - Clasificacion TransMilenio")
plt.tight_layout()

plt.savefig(
    "resultados/arbol_decision.png",
    dpi=300
)

plt.close()

# 13. Guardar metricas
with open(
    "resultados/metricas.txt",
    "w",
    encoding="utf-8"
) as archivo:

    archivo.write("RESULTADOS DEL MODELO\n\n")
    archivo.write(f"Registros utilizados: {len(datos)}\n")
    archivo.write(f"Entrenamiento: {len(X_train)}\n")
    archivo.write(f"Prueba: {len(X_test)}\n")
    archivo.write(f"Accuracy: {accuracy:.4f}\n\n")
    archivo.write(reporte)

print("\nArchivos generados:")
print("- resultados/matriz_confusion.png")
print("- resultados/arbol_decision.png")
print("- resultados/metricas.txt")

print("\nPROCESO FINALIZADO")
