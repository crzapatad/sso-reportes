from fastapi import FastAPI
from models import Reporte
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

reportes = []

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/reportes")
def crear_reporte(reporte: Reporte):
    reportes.append({
        "id": len(reportes) + 1,
        "descripcion": reporte.descripcion,
        "tipo": reporte.tipo,
        "riesgo": reporte.riesgo,
        "estado": "abierto"
    })
    return {"mensaje": "ok"}

@app.get("/reportes")
def obtener_reportes():
    return reportes

@app.put("/reportes/{id}")
def cerrar_reporte(id: int):
    for r in reportes:
        if r["id"] == id:
            r["estado"] = "cerrado"
    return {"mensaje": "cerrado"}