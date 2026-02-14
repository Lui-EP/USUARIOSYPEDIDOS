from application.ports.usuarios_port import UsuarioRepositoryPort
from domain.models import Usuario, UsuarioCreate, UsuarioUpdate


class UsuarioService:
    def __init__(self, repository: UsuarioRepositoryPort) -> None:
        self.repository = repository

    def create_usuario(self, data: UsuarioCreate) -> Usuario:
        return self.repository.create(data)

    def get_usuarios(self) -> list[Usuario]:
        return self.repository.get_all()

    def get_usuario(self, idusuario: int) -> Usuario | None:
        return self.repository.get_by_id(idusuario)

    def update_usuario(self, idusuario: int, data: UsuarioUpdate) -> Usuario | None:
        return self.repository.update(idusuario, data)

    def delete_usuario(self, idusuario: int) -> bool:
        return self.repository.delete(idusuario)
