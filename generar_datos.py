import numpy as np
import pandas as pd

# Semilla para reproducibilidad
np.random.seed(42)
N = 500

# Variables del aspirante
edad = np.random.randint(16, 30, N)
promedio = np.round(np.random.uniform(2.5, 5.0, N), 2)
puntaje_icfes = np.random.randint(180, 500, N)
ciudad = np.random.choice(
    ["Bogota", "Medellin", "Cali", "Barranquilla"], N
)
colegio = np.random.choice(
    ["Publico", "Privado", "Bilingue", "Tecnico"], N
)
actividades_extracurriculares = np.random.randint(0, 10, N)

# Regla de negocio (similar al ejercicio original)
buen_promedio = (promedio >= 4.0).astype(int)
buen_icfes = (puntaje_icfes >= 320).astype(int)

# 70% depende del promedio y 30% del ICFES
prob = buen_promedio * 0.7 + buen_icfes * 0.3

# Se agrega un pequeño ruido para hacerlo más realista
admitido = (
    prob + np.random.normal(0, 0.05, N) > 0.5
).astype(int)

# Crear DataFrame
df = pd.DataFrame({
    "edad": edad,
    "promedio": promedio,
    "puntaje_icfes": puntaje_icfes,
    "ciudad": ciudad,
    "colegio": colegio,
    "actividades_extracurriculares": actividades_extracurriculares,
    "admitido": admitido,
})

# Guardar archivo CSV
df.to_csv("aspirantes.csv", index=False)

print("Filas:", len(df), "| Admitidos:", int(df.admitido.sum()))