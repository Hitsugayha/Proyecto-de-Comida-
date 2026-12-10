import sys
from pathlib import Path

RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
if str(RAIZ_PROYECTO) not in sys.path:
    sys.path.insert(0, str(RAIZ_PROYECTO))

from nucleo.repositorios import RepositorioMenuJson, RepositorioPedidosJson
from nucleo.servicios import ServicioPedidos
from sistema_restaurante.consola_restaurante import ConsolaRestaurante


def ejecutar_sistema_restaurante() -> None:
    carpeta_datos = RAIZ_PROYECTO / "datos"
    repositorio_menu = RepositorioMenuJson(ruta_archivo=carpeta_datos / "menu.json")
    repositorio_pedidos = RepositorioPedidosJson(ruta_archivo=carpeta_datos / "pedidos.json")
    servicio = ServicioPedidos(repositorio_menu, repositorio_pedidos)
    consola = ConsolaRestaurante(servicio)
    consola.ejecutar()


if __name__ == "__main__":
    ejecutar_sistema_restaurante()
