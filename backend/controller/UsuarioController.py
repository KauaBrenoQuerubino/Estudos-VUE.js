from fastapi import APIRouter
from DTO import UsuarioDTO as md;
from service import UsuarioService as service



router = APIRouter(prefix="/usuario")

@router.post("/")
def criar_usuario(usuario: md.UsuarioCreate):
    return service.create(usuario)

@router.get("/{id}")
def achar_pelo_id(id):
    return service.read(id)

@router.get("/all/")
def achar_todos():
    return service.readAll()

@router.put("/")
def atualizar_usuario(usuario: md.UsuarioCreate):
    return service.update(usuario)

@router.delete("/{id}")
def deletar(id):
    return service.delete(id)
