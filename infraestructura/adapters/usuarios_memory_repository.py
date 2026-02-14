from application.ports.usuarios_port import UsuarioRepositoryPort
from domain.models import Usuario, UsuarioCreate, UsuarioUpdate


class UsuarioMemoryRepository(UsuarioRepositoryPort):
    def __init__(self) -> None:
        self._data: dict[int, Usuario] = {}
        self._next_id = 1

    def create(self, data: UsuarioCreate) -> Usuario:
        usuario = Usuario(idusuario=self._next_id, **data.model_dump())
        self._data[self._next_id] = usuario
        self._next_id += 1
        return usuario

    def get_all(self) -> list[Usuario]:
        return list(self._data.values())

    def get_by_id(self, idusuario: int) -> Usuario | None:
        return self._data.get(idusuario)

    def update(self, idusuario: int, data: UsuarioUpdate) -> Usuario | None:
        usuario_actual = self._data.get(idusuario)
        if not usuario_actual:
            return None

        payload = data.model_dump(exclude_unset=True)
        usuario_actualizado = usuario_actual.model_copy(update=payload)
        self._data[idusuario] = usuario_actualizado
        return usuario_actualizado

    def delete(self, idusuario: int) -> bool:
        return self._data.pop(idusuario, None) is not None
