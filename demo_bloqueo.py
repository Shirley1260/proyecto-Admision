import concurrent.futures
import threading
import time

import requests
import uvicorn
from fastapi import FastAPI

app = FastAPI(title="Demo Bloqueo - API Admisión Universitaria")


def evaluar_aspirantes():
    """
    Simula una evaluación masiva de aspirantes.
    Es una tarea intensiva de CPU para demostrar el bloqueo.
    """
    total = 0
    for i in range(60_000_000):
        total += i
    return total


@app.get("/evaluacion_def")
def evaluacion_def():
    evaluar_aspirantes()
    return {"mensaje": "Evaluación finalizada"}


@app.get("/evaluacion_async")
async def evaluacion_async():
    evaluar_aspirantes()
    return {"mensaje": "Evaluación finalizada"}


@app.get("/ping")
def ping():
    return {"estado": "API disponible"}


threading.Thread(
    target=lambda: uvicorn.run(
        app,
        host="127.0.0.1",
        port=8901,
        log_level="critical"
    ),
    daemon=True,
).start()

time.sleep(3)


def medir(endpoint):
    executor = concurrent.futures.ThreadPoolExecutor(max_workers=2)

    executor.submit(
        lambda: requests.get(f"http://127.0.0.1:8901{endpoint}")
    )

    time.sleep(0.2)

    inicio = time.perf_counter()

    requests.get("http://127.0.0.1:8901/ping")

    return round(time.perf_counter() - inicio, 2)


print("Ping durante /evaluacion_def:", medir("/evaluacion_def"), "s")

time.sleep(1)

print("Ping durante /evaluacion_async:", medir("/evaluacion_async"), "s")