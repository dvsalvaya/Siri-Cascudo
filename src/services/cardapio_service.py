from repository.estoque import Estoque

def get_cardapio() -> None:
    c = Estoque()
    for i in c:
        print(f" {i} para {c.get(i)[0]} - {c.get(i)[1]}")
    print(" 0 para sair\n")

def exist_this(id:int) -> bool:
    try:
        a = Estoque()[id]
        return 1
    except:
        return 0