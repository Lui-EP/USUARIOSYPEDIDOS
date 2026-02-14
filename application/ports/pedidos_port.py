from abc import ABC, abstractmethod

from domain.models import Pedido, PedidoCreate, PedidoUpdate


class PedidoRepositoryPort(ABC):
    @abstractmethod
    def create(self, data: PedidoCreate) -> Pedido:
        raise NotImplementedError

    @abstractmethod
    def get_all(self) -> list[Pedido]:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, idpedido: int) -> Pedido | None:
        raise NotImplementedError

    @abstractmethod
    def update(self, idpedido: int, data: PedidoUpdate) -> Pedido | None:
        raise NotImplementedError

    @abstractmethod
    def delete(self, idpedido: int) -> bool:
        raise NotImplementedError
