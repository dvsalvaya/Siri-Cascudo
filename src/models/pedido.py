from pydantic import BaseModel
from models.cliente import Cliente

class Pedido(BaseModel):
    def __init__(self, cliente:Cliente):
        self.nome = cliente
        self.pedido = []

    def pedir(self,id:int):
        pass

        