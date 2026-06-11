from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models
import schemas

from database import SessionLocal, engine

# Cria as tabelas no banco
models.Base.metadata.create_all(bind=engine)

app = FastAPI()


# Dependência do banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# =========================
# ESTUDANTES
# =========================

@app.post('/estudantes/', response_model=schemas.RespostaEstudante)
def criando_estudante(
    estudante: schemas.CriarEstudante,
    db: Session = Depends(get_db)
):
    db_estudante = models.Estudante(**estudante.model_dump())

    db.add(db_estudante)
    db.commit()
    db.refresh(db_estudante)

    return db_estudante


@app.get('/estudantes/', response_model=List[schemas.RespostaEstudante])
def lendo_estudantes(
    db: Session = Depends(get_db)
):
    estudantes = db.query(models.Estudante).all()

    return estudantes

@app.get('/estudantes/{estudante_id}',
         response_model=schemas.RespostaEstudante)
def ler_estudante(
    estudante_id: int,
    db: Session = Depends(get_db)
):
    estudante = db.query(models.Estudante).filter(
        models.Estudante.id == estudante_id
    ).first()

    if estudante is None:
        raise HTTPException(status_code=404,detail="Estudante não encontrado")
    return estudante

@app.delete('/estudantes/{estudante_id}')
def deletar_estudante(
    estudante_id: int,
    db: Session = Depends(get_db)
):
    estudante = db.query(models.Estudante).filter(
        models.Estudante.id == estudante_id
    ).first()

    if not estudante:
        raise HTTPException(
            status_code=404,
            detail="Estudante não encontrado"
        )

    db.delete(estudante)
    db.commit()

    return {"mensagem": "Estudante removido com sucesso"}

# =========================
# MATRÍCULAS
# =========================

@app.post('/matriculas/', response_model=schemas.RespostaMatricula)
def criando_matriculas(
    matricula: schemas.CriarMatricula,
    db: Session = Depends(get_db)
):
    db_matricula = models.Matriculas(**matricula.model_dump())

    db.add(db_matricula)
    db.commit()
    db.refresh(db_matricula)

    return db_matricula


@app.get('/matriculas/', response_model=List[schemas.RespostaMatricula])
def lendo_matriculas(
    db: Session = Depends(get_db)
):
    matriculas = db.query(models.Matriculas).all()

    return matriculas