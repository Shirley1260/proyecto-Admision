import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# Cargar los datos
df = pd.read_csv("aspirantes.csv")

# Variables predictoras y variable objetivo
X = df.drop(columns=["admitido"])
y = df["admitido"]

# Preprocesamiento
prep = ColumnTransformer([
    ("num", StandardScaler(), ["edad", "promedio", "puntaje_icfes", "actividades_extracurriculares"]),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["ciudad", "colegio"]),
])

# Transformar los datos de entrenamiento
X_preparado = prep.fit_transform(X)

# Entrenar el modelo
modelo = LogisticRegression(max_iter=1000)
modelo.fit(X_preparado, y)

# Nuevo aspirante (sin preprocesar)
nuevo = pd.DataFrame([{
    "edad": 14,
    "promedio": 4.5,
    "puntaje_icfes": 360,
    "ciudad": "Bogota",
    "colegio": "Publico",
    "actividades_extracurriculares": 3,
}])

# Esto generará un error porque el modelo espera
# datos ya transformados con StandardScaler y OneHotEncoder.
modelo.predict(nuevo)