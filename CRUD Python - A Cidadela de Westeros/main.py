from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()

class Personagem(BaseModel):
    nome: str
    casa: str
    titulo: str
    idade: int
    vivo: bool

@app.get("/")
def inicio():
    return "Bem-vindo à Cidadela de Westeros!"

@app.get("/personagens")
def listar_personagens():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM personagens")
    resultado = cursor.fetchall()

    conn.close()

    personagens = [dict(p) for p in resultado]

    for p in personagens:
        p["vivo"] = bool(p["vivo"])

    return personagens

@app.post("/personagens", status_code=201)
def cadastrar_personagem(personagem: Personagem):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO personagens (nome, casa, titulo, idade, vivo)
        VALUES (?, ?, ?, ?, ?)
    """, (
        personagem.nome,
        personagem.casa,
        personagem.titulo,
        personagem.idade,
        personagem.vivo
    ))

    conn.commit()
    conn.close()

    return personagem

@app.delete("/personagens/{nome}")
def deletar_personagem(nome: str):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM personagens WHERE nome = ?",
        (nome,)
    )

    removidos = cursor.rowcount

    conn.commit()
    conn.close()

    if removidos:
        return {"mensagem": f"{nome} foi removido(a)"}

    return {"erro": "Personagem não encontrado"}   

@app.put("/personagens/{nome}")
def atualizar_personagem(nome: str, novos_dados: Personagem):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE personagens
        SET nome = ?, casa = ?, titulo = ?, idade = ?, vivo = ?
        WHERE nome = ?
    """, (
        novos_dados.nome,
        novos_dados.casa,
        novos_dados.titulo,
        novos_dados.idade,
        novos_dados.vivo,
        nome
    ))

    atualizados = cursor.rowcount

    conn.commit()
    conn.close()

    if atualizados:
        return novos_dados

    return {"erro": "Personagem não encontrado"}

def criar_banco():
    conn = sqlite3.connect("westeros.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS personagens (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        casa TEXT,
        titulo TEXT,
        idade INTEGER,
        vivo BOOLEAN
    )
""")

    conn.commit()
    conn.close()

criar_banco()

def conectar():
    conn = sqlite3.connect("westeros.db")
    conn.row_factory = sqlite3.Row
    return conn