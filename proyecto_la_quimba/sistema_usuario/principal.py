import sys
from decimal import Decimal
from pathlib import Path

RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
if str(RAIZ_PROYECTO) not in sys.path:
    sys.path.insert(0, str(RAIZ_PROYECTO))

from nucleo.modelos import Plato
from nucleo.repositorios import RepositorioMenuJson, RepositorioPedidosJson
from nucleo.servicios import ServicioPedidos
from sistema_usuario.consola_usuario import ConsolaUsuario


def crear_menu_inicial() -> list[Plato]:
    return [
        Plato(numero=1, nombre="Causa con Langostinos", precio=Decimal("18.50")),
        Plato(numero=2, nombre="Arroz con Pollo", precio=Decimal("14.00")),
        Plato(numero=3, nombre="Seco de Res", precio=Decimal("16.50")),
    ]


def ejecutar_sistema_usuario() -> None:
    carpeta_datos = RAIZ_PROYECTO / "datos"
    repositorio_menu = RepositorioMenuJson(
        ruta_archivo=carpeta_datos / "menu.json",
        platos_iniciales=crear_menu_inicial(),
    )
    repositorio_pedidos = RepositorioPedidosJson(
        ruta_archivo=carpeta_datos / "pedidos.json",
    )
    servicio = ServicioPedidos(repositorio_menu, repositorio_pedidos)
    consola = ConsolaUsuario(servicio)

    platos = servicio.obtener_menu_del_dia()
    consola.mostrar_menu(platos)
    consola.solicitar_y_registrar_pedido()


if __name__ == "__main__":
    ejecutar_sistema_usuario()
