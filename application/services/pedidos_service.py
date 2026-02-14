from application.ports.pedidos_port import PedidoRepositoryPort
from domain.models import Pedido, PedidoCreate, PedidoUpdate


class PedidoService:
    def __init__(self, repository: PedidoRepositoryPort) -> None:
        self.repository = repository

    def create_pedido(self, data: PedidoCreate) -> Pedido:
        return self.repository.create(data)

    def get_pedidos(self) -> list[Pedido]:
        return self.repository.get_all()

    def get_pedido(self, idpedido: int) -> Pedido | None:
        return self.repository.get_by_id(idpedido)

    def update_pedido(self, idpedido: int, data: PedidoUpdate) -> Pedido | None:
        return self.repository.update(idpedido, data)

    def delete_pedido(self, idpedido: int) -> bool:
        return self.repository.delete(idpedido)
