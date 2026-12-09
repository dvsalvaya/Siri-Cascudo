from models.pedido import Pedido
from models.cliente import Cliente
from services.processar_pedido import salvar_pedido_mock, get_pedido_mock, salvar_pedido_db, get_pedido_db
from services.cardapio_service import get_cardapio, exist_this

def receber_pedido() -> list:
    pedidos = []
    get_cardapio()
    opcao = int(input("-> "))
    while opcao != 0:
        if not exist_this(opcao):
            print("\nNão temos isso\n")
            get_cardapio()
        else:
            pedidos.append(opcao)    
        opcao = int(input("-> "))
    return pedidos


def exibir_pedido():
    #print(get_pedido_db())
    historico = get_pedido_db()

    for i in historico:
        print(f"Cliente {i[1]}")
        print(f"\n pedido: {i[2]} - R${i[3]}")
            

def fazer_pedido(cliente:Cliente|None = None):
    p = Pedido(cliente=cliente)
    comanda = p.pedir(receber_pedido())
    if cliente:
        print(f"Olá, {cliente.get_nome()}")
    #if salvar_pedido_mock(comanda):
    #    print("Pedido enviado ao Bob")
    if salvar_pedido_db(comanda):
        print("Pedido enviado ao Bob")

    #exibir_pedido()


