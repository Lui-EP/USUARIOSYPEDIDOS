from application.ports.pedidos_port import PedidoRepositoryPort
from domain.models import Pedido, PedidoCreate, PedidoUpdate


class PedidoMemoryRepository(PedidoRepositoryPort):
    def __init__(self) -> None:
        self._data: dict[int, Pedido] = {}
        self._next_id = 1

    def create(self, data: PedidoCreate) -> Pedido:
        pedido = Pedido(idpedido=self._next_id, **data.model_dump())
        self._data[self._next_id] = pedido
        self._next_id += 1
        return pedido

    def get_all(self) -> list[Pedido]:
        return list(self._data.values())

    def get_by_id(self, idpedido: int) -> Pedido | None:
        return self._data.get(idpedido)

    def update(self, idpedido: int, data: PedidoUpdate) -> Pedido | None:
        pedido_actual = self._data.get(idpedido)
        if not pedido_actual:
            return None

        payload = data.model_dump(exclude_unset=True)
        pedido_actualizado = pedido_actual.model_copy(update=payload)
        self._data[idpedido] = pedido_actualizado
        return pedido_actualizado

    def delete(self, idpedido: int) -> bool:
        return self._data.pop(idpedido, None) is not None
