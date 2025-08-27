# CEDUP TIMBÓ
# Alunos: Luciano A. Zumach e Leonardo Loes
# 26/08/2025    2° 3
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import Dict

app = FastAPI(
    title="API de Cadastro de Alunos",
    description="API para realizar deletar, atualizar cadastros e lista de alunos.",
    version="1.2.1"
)

class Aluno(BaseModel):
    nome: str
    turma: str
    idade: int

db_alunos: Dict[int, Aluno] = {
    1: Aluno(nome="Marco Aurélio Moser", turma="2º Ano 3", idade=16),
    2: Aluno(nome="Luciano Augusto Zumach", turma="3º Ano 3", idade=18),
    3: Aluno(nome="Leonardo Loes", turma="3º Ano 1", idade=18),
}


#Endpoints da Api

@app.get("/")
def read_root():
    return {"message": "Bem-vindo à API de Cadastro de Alunos! Acesse /docs para a documentação interativa."}


@app.get("/alunos")
def pegar_todos_alunos():
    return db_alunos


@app.get("/alunos/{id}")
def pegar_aluno_por_id(id: int):
    if id not in db_alunos:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Aluno não encontrado")
    return db_alunos[id]


@app.post("/alunos/{id}", status_code=status.HTTP_201_CREATED)
def criar_aluno(id: int, aluno: Aluno):
    if id in db_alunos:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Esse aluno já existe")

    db_alunos[id] = aluno
    return {"message": "Aluno cadastrado com sucesso!", "matricula": id, "aluno": aluno}


@app.put("/alunos/{id}")
def atualizar_aluno(id: int, aluno: Aluno):
    if id not in db_alunos:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Aluno não encontrado")

    db_alunos[id] = aluno
    return {"message": "Cadastro do aluno atualizado com sucesso!", "aluno": aluno}


@app.delete("/alunos/{id}")
def deletar_aluno(id: int):
    if id not in db_alunos:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Aluno não encontrado")

    del db_alunos[id]
    return {"message": "Aluno deletado com sucesso!"}

