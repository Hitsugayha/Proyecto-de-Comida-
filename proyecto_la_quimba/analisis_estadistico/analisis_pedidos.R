# Análisis estadístico de pedidos - La Quimba (R 4.6.1)
# Ejecutar abriendo analisis_estadistico.Rproj en RStudio

paquetes_necesarios <- c("jsonlite", "dplyr", "ggplot2")
paquetes_faltantes <- paquetes_necesarios[!(paquetes_necesarios %in% installed.packages()[, "Package"])]
if (length(paquetes_faltantes) > 0) {
  install.packages(paquetes_faltantes)
}

library(jsonlite)
library(dplyr)
library(ggplot2)

ruta_json <- file.path("..", "datos", "pedidos.json")

if (!file.exists(ruta_json)) {
  stop("No se encontró datos/pedidos.json. Registra al menos un pedido desde el sistema de usuario.")
}

pedidos_raw <- fromJSON(ruta_json, flatten = TRUE)

if (length(pedidos_raw) == 0 || nrow(pedidos_raw) == 0) {
  stop("El archivo pedidos.json está vacío.")
}

pedidos <- pedidos_raw |>
  as_tibble() |>
  mutate(
    precio = as.numeric(plato.precio),
    estado = factor(ifelse(entregado, "Entregado", "Pendiente"), levels = c("Entregado", "Pendiente")),
    fecha_registro = as.POSIXct(fecha_registro, format = "%Y-%m-%dT%H:%M:%S"),
    fecha_entrega = as.POSIXct(fecha_entrega, format = "%Y-%m-%dT%H:%M:%S"),
    minutos_atencion = as.numeric(difftime(fecha_entrega, fecha_registro, units = "mins"))
  )

# 1. Resumen general (KPIs)
resumen_general <- pedidos |>
  summarise(
    total_pedidos = n(),
    entregados = sum(entregado),
    pendientes = sum(!entregado),
    porcentaje_entrega = round(mean(entregado) * 100, 1),
    ingresos_totales = sum(precio),
    ingresos_entregados = sum(precio[entregado]),
    ticket_promedio = round(mean(precio), 2),
    tiempo_promedio_min = round(mean(minutos_atencion, na.rm = TRUE), 1)
  )

print("=== RESUMEN GENERAL ===")
print(resumen_general)

# 2. Resumen por plato
resumen_platos <- pedidos |>
  group_by(plato = plato.nombre) |>
  summarise(
    cantidad = n(),
    ingresos_soles = sum(precio),
    .groups = "drop"
  ) |>
  arrange(desc(cantidad))

print("=== DEMANDA E INGRESOS POR PLATO ===")
print(resumen_platos)

# 3. Gráfico 1: Barras horizontales con cantidad de pedidos e ingresos por plato
grafico_platos <- ggplot(resumen_platos, aes(x = reorder(plato, cantidad), y = cantidad, fill = plato)) +
  geom_col(width = 0.6, show.legend = FALSE) +
  geom_text(
    aes(label = paste0(cantidad, " pedidos | S/ ", sprintf("%.2f", ingresos_soles))),
    hjust = -0.08,
    size = 3.8,
    fontface = "bold"
  ) +
  coord_flip() +
  scale_y_continuous(
    breaks = function(x) seq(0, ceiling(max(x)), by = 1),
    expand = expansion(mult = c(0, 0.35))
  ) +
  labs(
    title = "Cantidad de pedidos e ingresos por plato",
    subtitle = "Restaurante La Quimba",
    x = NULL,
    y = "Cantidad de pedidos"
  ) +
  theme_minimal(base_size = 12) +
  theme(
    plot.title = element_text(face = "bold"),
    panel.grid.minor = element_blank()
  )

print(grafico_platos)

# 4. Gráfico 2: Proporción de pedidos Entregados vs. Pendientes (gráfico de dona)
resumen_estado <- pedidos |>
  count(estado, .drop = FALSE) |>
  mutate(
    porcentaje = round(n / sum(n) * 100, 1),
    etiqueta = paste0(estado, "\n", n, " (", porcentaje, "%)")
  )

grafico_estado <- ggplot(resumen_estado, aes(x = 2, y = n, fill = estado)) +
  geom_col(width = 1, color = "white", linewidth = 1) +
  coord_polar(theta = "y") +
  xlim(0.5, 2.5) +
  geom_text(
    data = subset(resumen_estado, n > 0),
    aes(label = etiqueta),
    position = position_stack(vjust = 0.5),
    color = "white",
    fontface = "bold",
    size = 4
  ) +
  scale_fill_manual(values = c("Entregado" = "#2E7D32", "Pendiente" = "#EF6C00")) +
  labs(
    title = "Proporción de pedidos: Entregados vs. Pendientes",
    subtitle = paste0("Total analizado: ", nrow(pedidos), " pedidos"),
    fill = "Estado"
  ) +
  theme_void(base_size = 12) +
  theme(
    plot.title = element_text(face = "bold", hjust = 0.5),
    plot.subtitle = element_text(hjust = 0.5),
    legend.position = "bottom"
  )

print(grafico_estado)
