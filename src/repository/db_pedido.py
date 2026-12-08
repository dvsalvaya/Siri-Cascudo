from models.pedido import Pedido

pedidos = []

def salvar_pedido(pedido:Pedido) -> bool:
    pedidos.append(pedido)
    return True

def get_pedido():
    for i in pedidos:
        print(f"\n pedido: {i.get_nome()}")