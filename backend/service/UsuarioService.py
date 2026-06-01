from repository import UsuarioRepository as repository
from model import Usuario

def create(dto):

    usuario = Usuario.Usuario(
        id=None,
        nome=dto.nome,
        email=dto.email,
        senha=dto.nome
    )

    return repository.create(usuario)


def update(dto):

    usuario = Usuario.Usuario(
        id=dto.id,
        nome=dto.nome,
        email=dto.email,
        senha=dto.nome
    )

    return repository.update(usuario)


def read(id):
    return repository.read(id)

def readAll():
    return repository.readAll()

def delete(id):
    return repository.delete(id)

