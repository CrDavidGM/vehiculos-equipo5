import os
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, Column, Integer, String, Numeric, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = os.getenv(
    "DATABASE_URL", "sqlite:///./vehiculos.db"
)


def normalizar_database_url(url):
    if url.startswith((
        "postgres://",
        "postgresql://",
        "postgresql+psycopg2://"
    )):
        return "postgresql+psycopg://" + url.split("://", 1)[1]
    return url


DATABASE_URL = normalizar_database_url(DATABASE_URL)
engine = create_engine(DATABASE_URL)

Session = sessionmaker(bind=engine)
Base = declarative_base()


class Vehiculo(Base):
    __tablename__ = "vehiculos"

    id = Column(Integer, primary_key=True)
    placa = Column(String(15), nullable=False)
    peso = Column(Numeric(12, 2), nullable=False)
    fecha_hora = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )


Base.metadata.create_all(engine)

app = FastAPI(title="Registro de vehículos")


class Registro(BaseModel):
    placa: str = Field(min_length=3, max_length=15)
    peso: float = Field(gt=0, le=99999999)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/version")
def version():
    return {
        "servicio": "api",
        "version": os.getenv("APP_VERSION", "v1")
    }


@app.post("/vehiculos", status_code=201)
def crear(registro: Registro):
    with Session() as db:
        vehiculo = Vehiculo(
            placa=registro.placa.strip().upper(),
            peso=registro.peso
        )
        db.add(vehiculo)
        db.commit()
        db.refresh(vehiculo)
        return vehiculo


@app.get("/vehiculos")
def listar():
    with Session() as db:
        return db.query(Vehiculo).order_by(
            Vehiculo.id.desc()
        ).all()


@app.get("/vehiculos/{id}")
def consultar(id: int):
    with Session() as db:
        vehiculo = db.get(Vehiculo, id)
        if not vehiculo:
            raise HTTPException(404, "Registro no encontrado")
        return vehiculo


@app.put("/vehiculos/{id}")
def actualizar(id: int, registro: Registro):
    with Session() as db:
        vehiculo = db.get(Vehiculo, id)
        if not vehiculo:
            raise HTTPException(404, "Registro no encontrado")
        vehiculo.placa = registro.placa.strip().upper()
        vehiculo.peso = registro.peso
        db.commit()
        db.refresh(vehiculo)
        return vehiculo


@app.delete("/vehiculos/{id}")
def eliminar(id: int):
    with Session() as db:
        vehiculo = db.get(Vehiculo, id)
        if not vehiculo:
            raise HTTPException(404, "Registro no encontrado")
        db.delete(vehiculo)
        db.commit()
        return {"mensaje": "Registro eliminado"}
