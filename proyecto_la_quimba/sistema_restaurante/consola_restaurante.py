from decimal import Decimal
from nucleo.servicios import ServicioPedidos


def formatear_soles(monto: Decimal) -> str:
    return f"S/ {monto:.2f}"


class ConsolaRestaurante:
    def __init__(self, servicio: ServicioPedidos) -> None:
        self._servicio = servicio

    def mostrar_menu_acciones(self) -> str:
        print("\n=== Sistema del Restaurante - La Quimba ===")
        print("1. Registrar entrega")
        print("2. Ver pedidos")
        print("3. Salir")
        return input("Selecciona una opción: ").strip()

    def ver_pedidos(self) -> None:
        pedidos = self._servicio.listar_pedidos()
        print("\n--- Pedidos registrados ---")
        if not pedidos:
            print("No hay pedidos registrados.\n")
            return

        for pedido in pedidos:
            estado = "Entregado" if pedido.entregado else "Pendiente"
            print(
                f"{pedido.codigo} | Cliente: {pedido.cliente} | "
                f"Plato: {pedido.plato.nombre} ({formatear_soles(pedido.plato.precio)}) | "
                f"Estado: {estado}"
            )
        print()

    def registrar_entrega(self) -> None:
        codigo = input("\nIngresa el código del pedido (ej. PED-001): ").strip()
        try:
            pedido = self._servicio.registrar_entrega(codigo)
        except ValueError as error:
            print(f"\nNo se pudo registrar la entrega: {error}\n")
            return

        print(
            f"\nEntrega registrada: {pedido.codigo} de {pedido.cliente} "
            f"({pedido.plato.nombre}) marcado como entregado.\n"
        )

    def ejecutar(self) -> None:
        while True:
            opcion = self.mostrar_menu_acciones()
            if opcion == "1":
                self.registrar_entrega()
            elif opcion == "2":
                self.ver_pedidos()
            elif opcion == "3":
                print("\nSaliendo del sistema del restaurante.\n")
                break
            else:
                print("\nOpción no válida. Intenta nuevamente.\n")
