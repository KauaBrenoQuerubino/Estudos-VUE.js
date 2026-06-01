from pydantic import BaseModel

class UsuarioCreate(BaseModel):
    id: int
    nome: str
    email: str
    senha: str