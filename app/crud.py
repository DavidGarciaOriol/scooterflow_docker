from sqlalchemy.orm import Session
from app import models


# ZONAS

def crear_zona(db: Session, datos_zona):
    zona = models.Zona(**datos_zona.model_dump())
    db.add(zona)
    db.commit()
    db.refresh(zona)
    return zona


def obtener_zona(db: Session, zona_id: int):
    return db.query(models.Zona).filter(models.Zona.id == zona_id).first()


# PATINETES

def crear_patinete(db: Session, datos_patinete):
    patinete = models.Patinete(**datos_patinete.model_dump())
    db.add(patinete)
    db.commit()
    db.refresh(patinete)
    return patinete


def pasar_a_mantenimiento(db: Session, zona_id: int):
    patinetes = (
        db.query(models.Patinete)
        .filter(
            models.Patinete.zona_id == zona_id,
            models.Patinete.bateria < 15
        )
        .all()
    )

    for patinete in patinetes:
        patinete.estado = models.EstadoPatinete.mantenimiento

    db.commit()

    return patinetes
