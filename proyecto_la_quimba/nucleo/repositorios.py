import json
import os
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from typing import Protocol
from nucleo.modelos import Pedido, Plato


class RepositorioMenu(Protocol):
    def obtener_platos(self) -> list[Plato]: ...
    def buscar_por_numero(self, numero: int) -> Plato | None: ...


class RepositorioPedidos(Protocol):
    def siguiente_codigo(self) -> str: ...
    def guardar(self, pedido: Pedido) -> None: ...
    def buscar_por_codigo(self, codigo: str) -> Pedido | None: ...
    def listar_todos(self) -> list[Pedido]: ...


def _escribir_json_atomico(ruta: Path, datos: object) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    temporal = ruta.with_suffix(f"{ruta.suffix}.tmp")
    with temporal.open("w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=2)
        archivo.flush()
        os.fsync(archivo.fileno())
    os.replace(temporal, ruta)


class RepositorioMenuJson:
    def __init__(self, ruta_archivo: Path, platos_iniciales: list[Plato] | None = None) -> None:
        self._ruta = ruta_archivo
        if not self._ruta.exists() and platos_iniciales:
            self._guardar_platos(platos_iniciales)

    def _guardar_platos(self, platos: list[Plato]) -> None:
        datos = [
            {
                "numero": plato.numero,
                "nombre": plato.nombre,
                "precio": f"{plato.precio:.2f}",
            }
            for plato in platos
        ]
        _escribir_json_atomico(self._ruta, datos)

    def obtener_platos(self) -> list[Plato]:
        if not self._ruta.exists():
            return []
        with self._ruta.open("r", encoding="utf-8") as archivo:
            contenido = json.load(archivo)
        return [
            Plato(
                numero=int(item["numero"]),
                nombre=str(item["nombre"]),
                precio=Decimal(str(item["precio"])),
            )
            for item in contenido
        ]

    def buscar_por_numero(self, numero: int) -> Plato | None:
        return next((plato for plato in self.obtener_platos() if plato.numero == numero), None)


class RepositorioPedidosJson:
    def __init__(self, ruta_archivo: Path) -> None:
        self._ruta = ruta_archivo

    def _leer_mapa(self) -> dict[str, Pedido]:
        if not self._ruta.exists():
            return {}
        with self._ruta.open("r", encoding="utf-8") as archivo:
            contenido = json.load(archivo)

        pedidos: dict[str, Pedido] = {}
        for item in contenido:
            plato_data = item["plato"]
            plato = Plato(
                numero=int(plato_data["numero"]),
                nombre=str(plato_data["nombre"]),
                precio=Decimal(str(plato_data["precio"])),
            )
            fecha_reg_raw = item.get("fecha_registro")
            fecha_ent_raw = item.get("fecha_entrega")
            pedido = Pedido(
                codigo=str(item["codigo"]),
                cliente=str(item["cliente"]),
                plato=plato,
                entregado=bool(item.get("entregado", False)),
                fecha_registro=datetime.fromisoformat(fecha_reg_raw) if fecha_reg_raw else None,
                fecha_entrega=datetime.fromisoformat(fecha_ent_raw) if fecha_ent_raw else None,
            )
            pedidos[pedido.codigo] = pedido
        return pedidos

    def _escribir_mapa(self, pedidos: dict[str, Pedido]) -> None:
        datos = [
            {
                "codigo": pedido.codigo,
                "cliente": pedido.cliente,
                "plato": {
                    "numero": pedido.plato.numero,
                    "nombre": pedido.plato.nombre,
                    "precio": f"{pedido.plato.precio:.2f}",
                },
                "entregado": pedido.entregado,
                "fecha_registro": (
                    pedido.fecha_registro.isoformat(timespec="seconds")
                    if pedido.fecha_registro
                    else None
                ),
                "fecha_entrega": (
                    pedido.fecha_entrega.isoformat(timespec="seconds")
                    if pedido.fecha_entrega
                    else None
                ),
            }
            for pedido in pedidos.values()
        ]
        _escribir_json_atomico(self._ruta, datos)

    def _calcular_siguiente_codigo(self, pedidos: dict[str, Pedido]) -> str:
        max_numero = 0
        for codigo in pedidos:
            partes = codigo.split("-")
            if len(partes) == 2 and partes[1].isdigit():
                max_numero = max(max_numero, int(partes[1]))
        return f"PED-{max_numero + 1:03d}"

    def siguiente_codigo(self) -> str:
        pedidos = self._leer_mapa()
        return self._calcular_siguiente_codigo(pedidos)

    def guardar(self, pedido: Pedido) -> None:
        pedidos = self._leer_mapa()
        pedidos[pedido.codigo] = pedido
        self._escribir_mapa(pedidos)

    def buscar_por_codigo(self, codigo: str) -> Pedido | None:
        pedidos = self._leer_mapa()
        return pedidos.get(codigo.strip().upper())

    def listar_todos(self) -> list[Pedido]:
        return list(self._leer_mapa().values())
