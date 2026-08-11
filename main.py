import joblib
import pandas as pd

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field


# ==========================================
# CARGAR MODELO
# ==========================================

pipeline = joblib.load("modelo_admision.joblib")


# ==========================================
# CREAR APLICACIÓN FASTAPI
# ==========================================

app = FastAPI(
    title="API Admisión Universitaria"
)


# ==========================================
# CONFIGURAR FRONTEND
# ==========================================

templates = Jinja2Templates(
    directory="templates"
)

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


# ==========================================
# GET /
# MOSTRAR FRONTEND
# ==========================================

@app.get("/", response_class=HTMLResponse)
def inicio(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


# ==========================================
# DATOS DEL ASPIRANTE
# ==========================================

class Aspirante(BaseModel):

    edad: int = Field(
        ge=13,
        le=30
    )

    promedio: float = Field(
        ge=0.0,
        le=5.0
    )

    puntaje_icfes: int = Field(
        ge=180,
        le=500
    )

    ciudad: str

    colegio: str

    actividades_extracurriculares: int = Field(
        ge=0,
        le=10
    )


# ==========================================
# RESPUESTA DEL MODELO
# ==========================================

class Resultado(BaseModel):

    admitido: bool

    probabilidad: float


# ==========================================
# POST /evaluar
# EVALUAR ASPIRANTE
# ==========================================

@app.post(
    "/evaluar",
    response_model=Resultado
)
def evaluar(asp: Aspirante):

    datos = pd.DataFrame([
        asp.model_dump()
    ])

    pred = pipeline.predict(datos)[0]

    proba = pipeline.predict_proba(datos)[0][1]

    return Resultado(
        admitido=bool(pred),
        probabilidad=round(
            float(proba),
            4
        )
    )