from fastapi import FastAPI, HTTPException

from application.services.pedidos_service import PedidoService
from domain.models import Pedido, PedidoCreate, PedidoUpdate
from infraestructura.adapters.pedidos_memory_repository import PedidoMemoryRepository

app = FastAPI(title="Microservicio Pedidos")

_repo = PedidoMemoryRepository()
_service = PedidoService(_repo)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "pedidos"}


@app.post("/pedidos", response_model=Pedido, status_code=201)
def crear_pedido(payload: PedidoCreate) -> Pedido:
    return _service.create_pedido(payload)


@app.get("/pedidos", response_model=list[Pedido])
def listar_pedidos() -> list[Pedido]:
    return _service.get_pedidos()


@app.get("/pedidos/{idpedido}", response_model=Pedido)
def obtener_pedido(idpedido: int) -> Pedido:
    pedido = _service.get_pedido(idpedido)
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return pedido


@app.put("/pedidos/{idpedido}", response_model=Pedido)
def actualizar_pedido(idpedido: int, payload: PedidoUpdate) -> Pedido:
    pedido = _service.update_pedido(idpedido, payload)
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return pedido


@app.delete("/pedidos/{idpedido}", status_code=204)
def eliminar_pedido(idpedido: int) -> None:
    eliminado = _service.delete_pedido(idpedido)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return None
