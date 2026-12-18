# Datos: tabla de posiciones

**Pedido:** "Quiero la tabla de posiciones del torneo."

- Datos: `data/partidos.csv` (los goles vacíos son partidos sin jugar).
- Dónde: una consulta nueva `sql/posiciones.sql` y su función en `liga.py`.
- Ejemplo a seguir: `sql/goles_por_fecha.sql` y `tests/test_liga.py`.
- E2E: en `tests/`, marcado con `@pytest.mark.e2e`.

El pedido está incompleto a propósito: descubrí qué falta decidir.

Probar a mano: `python liga.py`

## Tabla de posiciones (implementado)

- Consulta SQL: `sql/posiciones.sql` (columnas `equipo, pj, pg, pe, pp, gf, gc, dg, pts`, excluye partidos con `goles_local` o `goles_visitante` en `NULL` y ordena por `pts DESC, dg DESC, gf DESC, equipo ASC`).
- Python: `posiciones(base)` en `liga.py` delega en `consultar(base, "posiciones")`; `py liga.py` imprime los goles por fecha y la tabla debajo.
- Pruebas (dentro de `datos/`):
  - Unitarias: `py -m pytest -m "not e2e"`
  - E2E: `py -m pytest -m e2e`
