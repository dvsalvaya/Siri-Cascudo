from fastapi import FastAPI
from src.services.processar_pedido import get_pedido_db

app = FastAPI()

@app.get("/")
def main():
    return {"Menssage":"Bem vindo ao Siri Cascudo"}

@app.get("/cardapio/")
def cardapio():
    return {"pedidos": get_pedido_db()}


