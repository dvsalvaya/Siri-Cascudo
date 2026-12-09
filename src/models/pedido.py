from pydantic import BaseModel
from models.cliente import Cliente
from repository.estoque import Estoque

class Pedido(BaseModel):
    cliente:Cliente|None

    def __init__(self, cliente):
        super().__init__(cliente=cliente)

    def pedir(self,ids:list) -> list:
        comanda = list()
        comanda.append(self.cliente.get_nome())
        for id in ids:
            comanda.append(Estoque()[id])
        return comanda

    # def get_pedidos(self):
    #     for i in self.itens:
    #         print()