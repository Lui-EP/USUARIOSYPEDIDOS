from abc import ABC, abstractmethod

from domain.models import Usuario, UsuarioCreate, UsuarioUpdate


class UsuarioRepositoryPort(ABC):
    @abstractmethod
    def create(self, data: UsuarioCreate) -> Usuario:
        raise NotImplementedError

    @abstractmethod
    def get_all(self) -> list[Usuario]:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, idusuario: int) -> Usuario | None:
        raise NotImplementedError

    @abstractmethod
    def update(self, idusuario: int, data: UsuarioUpdate) -> Usuario | None:
        raise NotImplementedError

    @abstractmethod
    def delete(self, idusuario: int) -> bool:
        raise NotImplementedError
