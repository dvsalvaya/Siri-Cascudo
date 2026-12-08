from repository.estoque import Estoque

def get_cardapio():
    c = Estoque()
    for i in c:
        print(f" {i} para {c.get(i)[0]} - {c.get(i)[1]}")

