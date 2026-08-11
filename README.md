# proyecto-Admision

Proyecto de admisión universitaria desarrollado como ejercicio práctico de clase. Esta aplicación integra generación y preprocesamiento de datos, entrenamiento de un modelo de Machine Learning, API REST con FastAPI y un frontend web.

## Características
- Modelo de clasificación entrenado y serializado (`modelo_admision.joblib`).
- Interfaz HTTP con FastAPI y plantillas Jinja2 para un frontend simple.
- Ejemplo de conjunto de datos: `aspirantes.csv`.

## Estructura del repositorio
- `main.py` - API principal (FastAPI). Contiene la carga del modelo y los endpoints.
- `aspirantes.csv` - Datos de ejemplo usados para análisis/entrenamiento.
- `modelo_admision.joblib` - Modelo serializado (no incluido en el repositorio por tamaño, agregar si se dispone).
- `templates/` - Plantillas HTML (index.html) para la interfaz.
- `static/` - Recursos estáticos (CSS/JS/imagenes) usados por el frontend.
- `requirements.txt` - Dependencias del proyecto.

## Requisitos
- Python 3.10+
- Las dependencias listadas en `requirements.txt` (pip install -r requirements.txt).

## Instalación y ejecución local
1. Clona el repositorio:
   ```bash
   git clone https://github.com/Shirley1260/proyecto-Admision.git
   ```
2. Entra al directorio del proyecto:
   ```bash
   cd proyecto-Admision
   ```
3. Crea y activa un entorno virtual (opcional pero recomendado):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Linux/macOS
   .\.venv\\Scripts\\activate  # Windows
   ```
4. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
5. Asegúrate de tener el archivo `modelo_admision.joblib` en la raíz del proyecto. Si no lo tienes, ejecuta tu script de entrenamiento para generarlo o coloca un modelo compatible.
6. Ejecuta la aplicación con uvicorn:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```
7. Abre en tu navegador:
   ```
   http://127.0.0.1:8000
   ```

## API
- **GET /**
  - Retorna la página principal (frontend) para ingresar datos del aspirante.

- **POST /evaluar**
  - Descripción: Evalúa un aspirante usando el modelo cargado.
  - Entrada (JSON):
    ```json
    {
      "edad": 20,
      "promedio": 4.0,
      "puntaje_icfes": 400,
      "ciudad": "Bogota",
      "colegio": "Publico",
      "actividades_extracurriculares": 3
    }
    ```
  - Respuesta (JSON):
    ```json
    {
      "admitido": true,
      "probabilidad": 0.8123
    }
    ```

## Ejemplos de uso

### Ejemplo curl

```bash
curl -X POST "http://127.0.0.1:8000/evaluar" \
  -H "Content-Type: application/json" \
  -d '{
    "edad": 20,
    "promedio": 4.0,
    "puntaje_icfes": 400,
    "ciudad": "Bogota",
    "colegio": "Publico",
    "actividades_extracurriculares": 3
  }'
```

### Ejemplo usando Python (requests)

```python
import requests

url = "http://127.0.0.1:8000/evaluar"
payload = {
    "edad": 20,
    "promedio": 4.0,
    "puntaje_icfes": 400,
    "ciudad": "Bogota",
    "colegio": "Publico",
    "actividades_extracurriculares": 3
}
resp = requests.post(url, json=payload)
print(resp.status_code)
print(resp.json())
```

## Entrenamiento y serialización del pipeline

A continuación un ejemplo mínimo con scikit-learn para entrenar y serializar un pipeline que acepte las columnas del CSV. Ajusta preprocessing, features y modelo según tus datos reales.

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
import joblib

# Cargar datos
df = pd.read_csv("aspirantes.csv")
X = df.drop(columns=["admitido"])
y = df["admitido"]

# Definir columnas
numeric_cols = ["edad", "promedio", "puntaje_icfes", "actividades_extracurriculares"]
cat_cols = ["ciudad", "colegio"]

# Preprocesamiento
numeric_transformer = StandardScaler()
cat_transformer = OneHotEncoder(handle_unknown="ignore", sparse=False)

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_cols),
        ("cat", cat_transformer, cat_cols),
    ]
)

# Pipeline completo
pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("clf", RandomForestClassifier(n_estimators=100, random_state=42))
])

# Entrenar
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
pipeline.fit(X_train, y_train)

# Evaluar (opcional)
print("Score test:", pipeline.score(X_test, y_test))

# Serializar
joblib.dump(pipeline, "modelo_admision.joblib")
```

## Notas importantes
- El proyecto espera que el pipeline cargado (`modelo_admision.joblib`) acepte un DataFrame con las mismas columnas que `aspirantes.csv` (excepto la columna objetivo `admitido`).
- Si tu modelo requiere preprocesamiento específico (encoding de variables categóricas, escalado, etc.), asegúrate de que ese preprocesamiento esté encapsulado dentro del pipeline serializado.

## Contribuciones
Si deseas contribuir: abre un issue o envía un pull request describiendo el cambio.

## Licencia
Este proyecto queda bajo la licencia MIT. Si prefieres otra licencia, modifícala según convenga.

## Contacto
Proyecto mantenido por Shirley1260.
