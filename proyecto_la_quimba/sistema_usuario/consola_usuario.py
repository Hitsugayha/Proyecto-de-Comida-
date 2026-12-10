from decimal import Decimal
from nucleo.modelos import Pedido, Plato
from nucleo.servicios import ServicioPedidos


def formatear_soles(monto: Decimal) -> str:
    return f"S/ {monto:.2f}"


class ConsolaUsuario:
    def __init__(self, servicio: ServicioPedidos) -> None:
        self._servicio = servicio

    def mostrar_menu(self, platos: list[Plato]) -> None:
        print("\n¡Bienvenido a La Quimba! Este es nuestro menú del día:\n")
        for plato in platos:
            print(f"{plato.numero}. {plato.nombre} - {formatear_soles(plato.precio)}")
        print()

    def solicitar_y_registrar_pedido(self) -> Pedido | None:
        respuesta = input("¿Quieres ordenar? (S/N): ").strip().lower()
        print()
        if respuesta != "s":
            print("Entendido. No se registró ningún pedido.\n")
            return None

        try:
            numero_plato = int(input("Ingresa el número del plato: ").strip())
            nombre_cliente = input("¿Cuál es tu nombre? ").strip()
            pedido = self._servicio.registrar_pedido(numero_plato, nombre_cliente)
        except ValueError as error:
            print(f"\nNo se pudo registrar el pedido: {error}\n")
            return None

        print(
            f"\nPedido {pedido.codigo} guardado para {pedido.cliente} "
            f"({pedido.plato.nombre} - {formatear_soles(pedido.plato.precio)}). "
            f"Su pedido estará listo en {self._servicio.TIEMPO_RECOJO_MINUTOS} minutos; "
            f"por favor acérquese al local para recoger. ¡Gracias por su compra!\n"
        )
        return pedido
