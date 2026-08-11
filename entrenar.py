import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


# ==========================================
# CARGAR DATOS
# ==========================================

df = pd.read_csv("aspirantes.csv")


# ==========================================
# VARIABLES
# ==========================================

X = df.drop(columns=["admitido"])
y = df["admitido"]


numericas = [
    "edad",
    "promedio",
    "puntaje_icfes",
    "actividades_extracurriculares"
]


categoricas = [
    "ciudad",
    "colegio"
]


# ==========================================
# PREPROCESADOR
# ==========================================

preprocesador = ColumnTransformer([
    (
        "num",
        StandardScaler(),
        numericas
    ),
    (
        "cat",
        OneHotEncoder(handle_unknown="ignore"),
        categoricas
    ),
])


# ==========================================
# MODELO
# ==========================================

pipeline = Pipeline([
    (
        "preprocesador",
        preprocesador
    ),
    (
        "modelo",
        LogisticRegression(max_iter=1000)
    ),
])


# ==========================================
# DIVIDIR DATOS
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# ==========================================
# ENTRENAR
# ==========================================

pipeline.fit(
    X_train,
    y_train
)


# ==========================================
# EVALUAR
# ==========================================

exactitud = pipeline.score(
    X_test,
    y_test
)

print(
    "Exactitud:",
    round(exactitud, 4)
)


# ==========================================
# GUARDAR MODELO
# ==========================================

joblib.dump(
    pipeline,
    "modelo_admision.joblib"
)

print(
    "Modelo guardado correctamente."
)