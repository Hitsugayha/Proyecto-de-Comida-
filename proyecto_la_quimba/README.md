# Proyecto La Quimba

## Estructura del proyecto
- `nucleo/`: Modelos (`modelos.py`), repositorios JSON (`repositorios.py`) y lógica de negocio (`servicios.py`) compartidos.
- `sistema_usuario/`: Aplicación de consola para que el cliente consulte el menú del día y registre su pedido.
- `sistema_restaurante/`: Aplicación de consola para que el restaurante consulte pedidos y registre entregas.
- `analisis_estadistico/`: Proyecto de RStudio (`analisis_estadistico.Rproj`) y script (`analisis_pedidos.R`) para analizar `datos/pedidos.json` en R 4.6.1.
- `datos/`: Carpeta donde se almacenan `menu.json` y `pedidos.json`.

## Ejecución
1. **Python (3.14.7)** desde la carpeta `proyecto_la_quimba`:
   - Sistema del usuario: `python sistema_usuario/principal.py`
   - Sistema del restaurante: `python sistema_restaurante/principal.py`
2. **RStudio (R 4.6.1)**:
   - Abre `analisis_estadistico/analisis_estadistico.Rproj` y ejecuta `analisis_pedidos.R`.
