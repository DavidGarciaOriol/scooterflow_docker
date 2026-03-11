from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum


class EstadoPatinete(str, Enum):
    disponible = "disponible"
    en_uso = "en_uso"
    mantenimiento = "mantenimiento"
    sin_bateria = "sin_bateria"


class ZonaBase(BaseModel):
    nombre: str
    codigo_postal: str
    limite_velocidad: int


class ZonaCrear(ZonaBase):
    pass


class ZonaRespuesta(ZonaBase):
    id: int

    class Config:
        from_attributes = True


class PatineteBase(BaseModel):
    numero_serie: str
    modelo: str
    bateria: int = Field(..., ge=0, le=100)
    estado: EstadoPatinete = EstadoPatinete.disponible
    zona_id: int
    puntuacion_usuario: Optional[float] = None


class PatineteCrear(PatineteBase):
    pass


class PatineteRespuesta(PatineteBase):
    id: int

    class Config:
        from_attributes = True
