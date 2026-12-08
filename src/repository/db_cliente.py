from models.cliente import Cliente

clientes = []

def salvar_cliente(cliente:Cliente) -> bool:
    clientes.append(cliente)
    return True

def get_cliente():
    for i in clientes:
        print(f"\n Cliente: {i.get_nome()}")