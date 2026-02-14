from fastapi import FastAPI, HTTPException

from application.services.usuarios_service import UsuarioService
from domain.models import Usuario, UsuarioCreate, UsuarioUpdate
from infraestructura.adapters.usuarios_memory_repository import UsuarioMemoryRepository

app = FastAPI(title="Microservicio Usuarios")

_repo = UsuarioMemoryRepository()
_service = UsuarioService(_repo)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "usuarios"}


@app.post("/usuarios", response_model=Usuario, status_code=201)
def crear_usuario(payload: UsuarioCreate) -> Usuario:
    return _service.create_usuario(payload)


@app.get("/usuarios", response_model=list[Usuario])
def listar_usuarios() -> list[Usuario]:
    return _service.get_usuarios()


@app.get("/usuarios/{idusuario}", response_model=Usuario)
def obtener_usuario(idusuario: int) -> Usuario:
    usuario = _service.get_usuario(idusuario)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario


@app.put("/usuarios/{idusuario}", response_model=Usuario)
def actualizar_usuario(idusuario: int, payload: UsuarioUpdate) -> Usuario:
    usuario = _service.update_usuario(idusuario, payload)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario


@app.delete("/usuarios/{idusuario}", status_code=204)
def eliminar_usuario(idusuario: int) -> None:
    eliminado = _service.delete_usuario(idusuario)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return None
