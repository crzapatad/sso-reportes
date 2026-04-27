from pydantic import BaseModel

class Reporte(BaseModel):
    descripcion: str
    tipo: str
    riesgo: str