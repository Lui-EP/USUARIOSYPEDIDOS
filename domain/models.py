from pydantic import BaseModel, Field, field_validator


class UsuarioBase(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=120)
    email: str = Field(..., min_length=3, max_length=254)

    @field_validator("email")
    @classmethod
    def validar_email_basico(cls, value: str) -> str:
        # Validacion basica para evitar dependencia de email-validator.
        if "@" not in value or value.startswith("@") or value.endswith("@"):
            raise ValueError("Email invalido")
        return value


class UsuarioCreate(UsuarioBase):
    pass


class UsuarioUpdate(BaseModel):
    nombre: str | None = Field(default=None, min_length=1, max_length=120)
    email: str | None = Field(default=None, min_length=3, max_length=254)

    @field_validator("email")
    @classmethod
    def validar_email_basico(cls, value: str | None) -> str | None:
        if value is None:
            return value
        if "@" not in value or value.startswith("@") or value.endswith("@"):
            raise ValueError("Email invalido")
        return value


class Usuario(UsuarioBase):
    idusuario: int


class PedidoBase(BaseModel):
    idusuario: int
    descripcion: str = Field(..., min_length=1, max_length=255)
    total: float = Field(..., gt=0)


class PedidoCreate(PedidoBase):
    pass


class PedidoUpdate(BaseModel):
    idusuario: int | None = None
    descripcion: str | None = Field(default=None, min_length=1, max_length=255)
    total: float | None = Field(default=None, gt=0)


class Pedido(PedidoBase):
    idpedido: int
