from pydantic import BaseModel

class Cliente(BaseModel):
    nome:str|None
    def __init__(self,nome:str|None = None):
        super().__init__(nome = nome)
    def get_nome(self):
        return self.nome