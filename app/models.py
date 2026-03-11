from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy import Enum as SqlEnum
from app.database import Base
import enum


class EstadoPatinete(enum.Enum):
    disponible = "disponible"
    en_uso = "en_uso"
    mantenimiento = "mantenimiento"
    sin_bateria = "sin_bateria"


class Zona(Base):
    __tablename__ = "zonas"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    codigo_postal = Column(String, nullable=False)
    limite_velocidad = Column(Integer, nullable=False)

    patinetes = relationship(
        "Patinete",
        back_populates="zona",
        cascade="all, delete-orphan"
    )


class Patinete(Base):
    __tablename__ = "patinetes"

    id = Column(Integer, primary_key=True, index=True)
    numero_serie = Column(String, unique=True, nullable=False)
    modelo = Column(String, nullable=False)
    bateria = Column(Integer, nullable=False)
    estado = Column(
        SqlEnum(EstadoPatinete),
        default=EstadoPatinete.disponible,
        nullable=False
    )
    puntuacion_usuario = Column(Float, nullable=True)


    zona_id = Column(Integer, ForeignKey("zonas.id"), nullable=False)

    zona = relationship("Zona", back_populates="patinetes")
