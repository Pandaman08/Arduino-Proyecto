# Guía del Paquete de Entrega — Actualización de Artículo Científico (*Ingeniare*)

## 1. Propósito del paquete
Este paquete contiene toda la documentación, evidencias técnicas, resultados computacionales, tablas, figuras científicas y guías editoriales necesarias para que un asistente de investigación (p. ej. ChatGPT), **sin acceso directo al repositorio `Arduino-Proyecto`**, pueda actualizar el manuscrito original `ARTICULO_FASE3.docx` conservando su formato *Ingeniare*.

## 2. Estructura de carpetas
```text
ENTREGA_FINAL/
├── ARTICULO_FASE3.docx               # Documento original en Word (trabajar sobre una copia)
├── BASE_ARTICULO_ACTUALIZADO.md      # Documento maestro acumulativo (Fases 01 a 08)
├── dataset_secado_cafe.csv           # Dataset procesado por el ETL (3828 filas × 5 cols)
├── LEEME_ENTREGA.md                  # Esta guía de consulta
├── MANIFIESTO_ENTREGA.csv            # Inventario con rutas, tamaños y SHA-256
└── evidencias/                       # Recursos gráficos, métricas, predicciones y logs
    ├── fig1_arquitectura_edge_cloud.mmd
    ├── fig_protocolo_req_ack.mmd
    ├── fig_pipeline_ml.mmd
    ├── fig_er_sqlite.mmd
    ├── fig_flujo_experimental.mmd
    ├── tabla_dataset_resumen.csv
    └── evaluacion/
        ├── figuras/                  # 10 gráficos científicos (PNG 300 DPI + SVG)
        ├── metricas/                 # 9 tablas CSV + resumen_evaluacion.json
        ├── predicciones/             # Predicciones y residuos (Trial 3 y LOTO 3828)
        ├── pruebas/                  # pytest_log.txt
        ├── reproducibilidad/         # manifiesto.csv + hashes_productivos.json
        └── scripts/                  # evaluar_modelos.py + generar_figuras.py
```

## 3. Orden recomendado de consulta
1. **Ficha maestra definitiva:** Consultar primero `BASE_ARTICULO_ACTUALIZADO.md` $\rightarrow$ **Sección `8.11` (*Ficha maestra definitiva para la redacción del artículo*)** y **Sección `8.12` (*Instrucciones editoriales para actualizar el Word*)**.
2. **Matriz de edición paso a paso:** Consultar **Sección `7.13` (*Matriz editorial de actualización del Word*)** y **Sección `8.7` (*Selección auditada de tablas y figuras*)**.
3. **Resultados científicos y tablas:** Consultar `evidencias/evaluacion/metricas/` (`tabla_b` a `tabla_f`, `ablacion_variables.csv`, `cercano_al_final_trial3.csv`) y **Sección `6.7`–`6.20`**.
4. **Gráficos científicos y diagramas:**
   - Figuras numéricas listas en `evidencias/evaluacion/figuras/` (`fig01` a `fig10` en PNG 300 DPI y SVG).
   - Diagramas conceptuales Mermaid en `evidencias/*.mmd` (cuyo código completo también está embebido en la Fase 05 de `BASE_ARTICULO_ACTUALIZADO.md`).
5. **Afirmaciones permitidas y prohibidas:** Revisar **Sección `8.13`** antes de redactar Resumen, Resultados y Conclusiones.

## 4. Decisiones pendientes y limitaciones conocidas
- **Decisiones que requieren confirmación del investigador (`8.14`):** Título definitivo (Alt. 1 recomendada), exclusividad en café, fotografía real de `Figura 2` (`ENABLE_HEATER=0`), inclusión/retiro de DPV ($I4$), vistas ocultas en Streamlit, capturas de Streamlit/Flutter, costo actualizado vs. histórico (`S/ 111,70`), ORCID, verificación de referencias `[7]`, `[28]`, `[29]`, `[30]` y licencia exacta de Zenodo (`10.5281/zenodo.16729583`).
- **Limitaciones científicas:** No se realizaron ensayos de campo en La Libertad ($I7$–$I9$ sin medir); el dataset Zenodo proviene de horno y microondas (`381` colisiones de predictores); las metas originales ($R^2 > 0,85$, $\text{MAE} \le 45\text{ min}$) no fueron alcanzadas ($R^2 = 0,7602$, $\text{MAE} = 1,5574\text{ h}$); y `40` pruebas `pytest` + `flutter test` quedaron bloqueadas por ausencia de `pyserial`/`g++`/Flutter SDK en el entorno de evaluación.
- *Nota sobre archivo fuente Zenodo:* Se excluyó `Table S1 - for reviewing purpose.xlsx` de este paquete hasta confirmar el sabor exacto de licencia Creative Commons en Zenodo; se incluye el CSV derivado `dataset_secado_cafe.csv`.

