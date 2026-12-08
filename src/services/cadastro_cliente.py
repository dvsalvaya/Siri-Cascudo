from models.cliente import Cliente
from repository.db_cliente import salvar_cliente

def cadastro(nome:str):
    c = Cliente(nome)
    if salvar_cliente(c):
        print("\n cliente salvo \n")
    else:
        print("Erro ao salvar cliente")