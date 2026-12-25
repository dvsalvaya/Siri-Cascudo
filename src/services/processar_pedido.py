from sqlite3 import connect
from repository.db_pedido import historico


def criar_banco():
    con = connect("banco_pedidos.db")
    cur = con.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS pedidos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente TEXT,
    nome TEXT, 
    preco REAL
    )""")

def salvar_pedido_db(comanda:list) -> bool:
    con = connect("banco_pedidos.db")
    cur = con.cursor()
    cliente = comanda[0]
    for i in range(len(comanda)-1):
        i+=1
        cur.execute("INSERT INTO pedidos(cliente, nome, preco) VALUES (?,?,?)",(cliente,comanda[i][0], comanda[i][1]))

    con.commit()   
    con.close()

def get_pedido_db() -> list:
    con = connect("banco_pedidos.db")
    cur = con.cursor()
    cur.execute("""
    SELECT * FROM pedidos
""")
    return cur.fetchall()


def salvar_pedido_mock(comanda:dict[int:list]) -> bool:
    historico.append(comanda)
    return True

def get_pedido_mock() -> list :
    return historico

if __name__=="__main__":
    print(get_pedido_db())