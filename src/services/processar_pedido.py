from models.pedido import Pedido
from repository.db_pedido import pedidos

def salvar_pedido_db(p:Pedido):
    pass

def salvar_pedido_mock(p:Pedido):
    pedidos.append()