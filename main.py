# =============================
# API REST - Cadastro de Usuários
# Desenvolvedor: Danilo Barbosa da Silva
# Tecnologia: FastAPI
# =============================

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="API Cadastro - Danilo Barbosa")

# Simulando banco de dados em memória
usuarios = []

class Usuario(BaseModel):
    id: int
    nome: str
    email: str

# =============================
# ROTAS
# =============================

@app.get("/")
def home():
    return {"mensagem": "API desenvolvida por Danilo Barbosa"}

@app.post("/usuarios", response_model=Usuario)
def criar_usuario(usuario: Usuario):
    for u in usuarios:
        if u.id == usuario.id:
            raise HTTPException(status_code=400, detail="ID já cadastrado")
    usuarios.append(usuario)
    return usuario

@app.get("/usuarios", response_model=List[Usuario])
def listar_usuarios():
    return usuarios

@app.get("/usuarios/{usuario_id}")
def buscar_usuario(usuario_id: int):
    for u in usuarios:
        if u.id == usuario_id:
            return u
    raise HTTPException(status_code=404, detail="Usuário não encontrado")

@app.put("/usuarios/{usuario_id}")
def atualizar_usuario(usuario_id: int, usuario: Usuario):
    for index, u in enumerate(usuarios):
        if u.id == usuario_id:
            usuarios[index] = usuario
            return usuario
    raise HTTPException(status_code=404, detail="Usuário não encontrado")

@app.delete("/usuarios/{usuario_id}")
def deletar_usuario(usuario_id: int):
    for u in usuarios:
        if u.id == usuario_id:
            usuarios.remove(u)
            return {"mensagem": "Usuário removido com sucesso"}
    raise HTTPException(status_code=404, detail="Usuário não encontrado")

# =============================
# Para rodar:
# 1. pip install fastapi uvicorn
# 2. uvicorn main:app --reload
# =============================
