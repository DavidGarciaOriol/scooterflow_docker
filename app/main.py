from fastapi import FastAPI
from fastapi import Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import crud, esquemas

app = FastAPI()

@app.get("/")
def raiz():
    return {"mensaje": "ScooterFlow API funcionando"}

def obtener_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/zonas", response_model=esquemas.ZonaRespuesta)
def crear_zona(zona: esquemas.ZonaCrear, db: Session = Depends(obtener_db)):
    return crud.crear_zona(db, zona)


@app.post("/patinetes", response_model=esquemas.PatineteRespuesta)
def crear_patinete(patinete: esquemas.PatineteCrear, db: Session = Depends(obtener_db)):
    return crud.crear_patinete(db, patinete)


@app.post("/zonas/{zona_id}/mantenimiento")
def mantenimiento_zona(zona_id: int, db: Session = Depends(obtener_db)):
    patinetes = crud.pasar_a_mantenimiento(db, zona_id)
    return {"patinetes_actualizados": len(patinetes)}
