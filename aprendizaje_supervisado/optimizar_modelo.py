
import os
import pandas as pd
import joblib

from sklearn.model_selection import (
    train_test_split,
    GridSearchCV,
    StratifiedKFold
)

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
    f1_score
)

import matplotlib.pyplot as plt


# =====================================================
# 1. CONFIGURACIÓN DE RUTAS
# =====================================================

RUTA_DATASET = "datos/dataset_entrenamiento.csv"
RUTA_RESULTADOS = "resultados"

os.makedirs(RUTA_RESULTADOS, exist_ok=True)


# =====================================================
# 2. CARGAR DATASET
# =====================================================

print("\n========================================")
print(" OPTIMIZACIÓN DEL MODELO DE TRANSMILENIO")
print("========================================\n")

if not os.path.exists(RUTA_DATASET):
    raise FileNotFoundError(
        f"No se encontró el dataset: {RUTA_DATASET}\n"
        "Ejecuta primero preparar_dataset.py"
    )

df = pd.read_csv(RUTA_DATASET)

print("Dataset cargado correctamente.")
print("Cantidad de registros:", len(df))


# =====================================================
# 3. SELECCIÓN DE VARIABLES
# =====================================================

variables = [
    "route_type",
    "cantidad_viajes",
    "cantidad_servicios",
    "tipo_codigo",
    "longitud_nombre"
]

variable_objetivo = "operador"

df = df.dropna(subset=variables + [variable_objetivo])

X = df[variables]
y = df[variable_objetivo]


# =====================================================
# 4. FILTRAR CLASES CON POCOS REGISTROS
# =====================================================

conteo_clases = y.value_counts()

clases_validas = conteo_clases[
    conteo_clases >= 10
].index

df = df[df[variable_objetivo].isin(clases_validas)]

X = df[variables]
y = df[variable_objetivo]

print("\nDistribución de clases utilizadas:")
print(y.value_counts())

print("\nTotal de registros utilizados:", len(df))
print("Cantidad de operadores:", y.nunique())


# =====================================================
# 5. DIVIDIR DATOS DE ENTRENAMIENTO Y PRUEBA
# =====================================================

X_entrenamiento, X_prueba, y_entrenamiento, y_prueba = (
    train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )
)

print("\nDatos divididos correctamente.")
print("Registros de entrenamiento:", len(X_entrenamiento))
print("Registros de prueba:", len(X_prueba))


# =====================================================
# 6. PREPROCESAMIENTO
# =====================================================

variables_categoricas = [
    "route_type",
    "tipo_codigo"
]

variables_numericas = [
    "cantidad_viajes",
    "cantidad_servicios",
    "longitud_nombre"
]

preprocesamiento = ColumnTransformer(
    transformers=[
        (
            "categoricas",
            OneHotEncoder(handle_unknown="ignore"),
            variables_categoricas
        ),
        (
            "numericas",
            "passthrough",
            variables_numericas
        )
    ]
)


# =====================================================
# 7. CREAR PIPELINE
# =====================================================

pipeline = Pipeline(
    steps=[
        ("preprocesamiento", preprocesamiento),
        (
            "modelo",
            DecisionTreeClassifier(
                random_state=42,
                class_weight="balanced"
            )
        )
    ]
)


# =====================================================
# 8. CONFIGURAR BÚSQUEDA DE HIPERPARÁMETROS
# =====================================================

parametros = {
    "modelo__criterion": ["gini", "entropy"],
    "modelo__max_depth": [3, 5, 7, 10, None],
    "modelo__min_samples_leaf": [2, 3, 5, 10]
}

validacion_cruzada = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)


# =====================================================
# 9. OPTIMIZAR MODELO
# =====================================================

print("\nIniciando búsqueda de mejores parámetros...")
print("Este proceso puede tardar algunos minutos.\n")

busqueda = GridSearchCV(
    estimator=pipeline,
    param_grid=parametros,
    scoring="f1_macro",
    cv=validacion_cruzada,
    n_jobs=-1,
    verbose=1
)

busqueda.fit(
    X_entrenamiento,
    y_entrenamiento
)

mejor_modelo = busqueda.best_estimator_

print("\n========================================")
print(" RESULTADOS DE LA OPTIMIZACIÓN")
print("========================================")

print("\nMejores parámetros encontrados:")
print(busqueda.best_params_)

print("\nMejor F1 macro en validación cruzada:")
print(round(busqueda.best_score_, 4))


# =====================================================
# 10. EVALUAR MODELO OPTIMIZADO
# =====================================================

predicciones = mejor_modelo.predict(X_prueba)

exactitud = accuracy_score(
    y_prueba,
    predicciones
)

f1_macro = f1_score(
    y_prueba,
    predicciones,
    average="macro",
    zero_division=0
)

reporte = classification_report(
    y_prueba,
    predicciones,
    zero_division=0
)

matriz = confusion_matrix(
    y_prueba,
    predicciones,
    labels=mejor_modelo.classes_
)

print("\n========================================")
print(" EVALUACIÓN DEL MODELO")
print("========================================")

print(f"\nExactitud (Accuracy): {exactitud:.4f}")
print(f"F1 macro en prueba: {f1_macro:.4f}")

print("\nReporte de clasificación:")
print(reporte)

print("\nMatriz de confusión:")
print(matriz)


# =====================================================
# 11. GUARDAR MATRIZ DE CONFUSIÓN
# =====================================================

visualizacion = ConfusionMatrixDisplay(
    confusion_matrix=matriz,
    display_labels=mejor_modelo.classes_
)

fig, ax = plt.subplots(figsize=(10, 8))

visualizacion.plot(
    ax=ax,
    cmap="Blues",
    xticks_rotation=45,
    values_format="d"
)

plt.title("Matriz de confusión - Modelo optimizado")
plt.tight_layout()

plt.savefig(
    os.path.join(
        RUTA_RESULTADOS,
        "matriz_confusion_optimizada.png"
    ),
    dpi=300
)

plt.close()

print("\nMatriz de confusión guardada.")


# =====================================================
# 12. GUARDAR MÉTRICAS
# =====================================================

ruta_metricas = os.path.join(
    RUTA_RESULTADOS,
    "metricas_optimizadas.txt"
)

with open(ruta_metricas, "w", encoding="utf-8") as archivo:
    archivo.write("RESULTADOS DEL MODELO OPTIMIZADO\n")
    archivo.write("================================\n\n")

    archivo.write(
        f"Registros utilizados: {len(df)}\n"
    )

    archivo.write(
        f"Accuracy: {exactitud:.4f}\n"
    )

    archivo.write(
        f"F1 macro en prueba: {f1_macro:.4f}\n\n"
    )

    archivo.write(
        f"Mejores parámetros: {busqueda.best_params_}\n\n"
    )

    archivo.write(
        f"F1 macro validación cruzada: {busqueda.best_score_:.4f}\n\n"
    )

    archivo.write("Reporte de clasificación:\n")
    archivo.write(reporte)

    archivo.write("\n\nMatriz de confusión:\n")
    archivo.write(str(matriz))


# =====================================================
# 13. GUARDAR MODELO ENTRENADO
# =====================================================

ruta_modelo = os.path.join(
    RUTA_RESULTADOS,
    "modelo_transmilenio.pkl"
)

joblib.dump(
    mejor_modelo,
    ruta_modelo
)

print("\nModelo guardado correctamente.")


# =====================================================
# 14. RESUMEN FINAL
# =====================================================

print("\n========================================")
print(" PROCESO FINALIZADO")
print("========================================")

print(f"Accuracy: {exactitud * 100:.2f}%")
print(f"F1 macro: {f1_macro:.4f}")

print("\nArchivos generados:")
print("- resultados/modelo_transmilenio.pkl")
print("- resultados/matriz_confusion_optimizada.png")
print("- resultados/metricas_optimizadas.txt")

print("\nOptimización completada correctamente.")
