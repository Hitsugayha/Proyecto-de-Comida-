from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass(frozen=True)
class Plato:
    numero: int
    nombre: str
    precio: Decimal


@dataclass
class Pedido:
    codigo: str
    cliente: str
    plato: Plato
    entregado: bool = False
    fecha_registro: datetime | None = None
    fecha_entrega: datetime | None = None
