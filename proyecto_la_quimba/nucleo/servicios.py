from datetime import datetime
from nucleo.modelos import Pedido, Plato
from nucleo.repositorios import RepositorioMenu, RepositorioPedidos


class ServicioPedidos:
    TIEMPO_RECOJO_MINUTOS = 30

    def __init__(
        self,
        repositorio_menu: RepositorioMenu,
        repositorio_pedidos: RepositorioPedidos,
    ) -> None:
        self._repositorio_menu = repositorio_menu
        self._repositorio_pedidos = repositorio_pedidos

    def obtener_menu_del_dia(self) -> list[Plato]:
        return self._repositorio_menu.obtener_platos()

    def registrar_pedido(self, numero_plato: int, nombre_cliente: str) -> Pedido:
        nombre_limpio = nombre_cliente.strip()
        if not nombre_limpio:
            raise ValueError("El nombre del cliente no puede estar vacío.")

        plato = self._repositorio_menu.buscar_por_numero(numero_plato)
        if plato is None:
            raise ValueError("El número de plato seleccionado no existe en el menú.")

        codigo = self._repositorio_pedidos.siguiente_codigo()
        pedido = Pedido(
            codigo=codigo,
            cliente=nombre_limpio,
            plato=plato,
            fecha_registro=datetime.now(),
        )
        self._repositorio_pedidos.guardar(pedido)
        return pedido

    def listar_pedidos(self) -> list[Pedido]:
        return self._repositorio_pedidos.listar_todos()

    def registrar_entrega(self, codigo_pedido: str) -> Pedido:
        codigo_limpio = codigo_pedido.strip().upper()
        if not codigo_limpio:
            raise ValueError("Debes ingresar un código de pedido.")

        pedido = self._repositorio_pedidos.buscar_por_codigo(codigo_limpio)
        if pedido is None:
            raise ValueError(f"No existe un pedido con el código {codigo_limpio}.")

        if pedido.entregado:
            raise ValueError(f"El pedido {codigo_limpio} ya fue registrado como entregado.")

        pedido.entregado = True
        pedido.fecha_entrega = datetime.now()
        self._repositorio_pedidos.guardar(pedido)
        return pedido
