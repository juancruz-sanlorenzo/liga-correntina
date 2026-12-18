# Plan: Tabla de posiciones

**Módulo:** `datos`
**Spec:** `spec.md`

## Archivo de código
Según `datos/README.md` y `docs/estandares/datos.md`, la consulta SQL vive aparte de Python:

- `datos/sql/posiciones.sql` (consulta nueva)
- `datos/liga.py` (función `posiciones` y salida en `if __name__ == "__main__":`)

## Enfoque
Se unifican partidos como local y visitante mediante un `WITH` y `UNION ALL`, filtrando los que tengan `goles_local` o `goles_visitante` en `NULL`.
Sobre ese conjunto se agrupa por `equipo` calculando `pj`, `pg`, `pe`, `pp`, `gf`, `gc`, `dg` y `pts` con `CASE`, y se aplica `ORDER BY pts DESC, dg DESC, gf DESC, equipo ASC`.
En `liga.py`, `posiciones(base)` solo delega en `consultar(base, "posiciones")` y el bloque principal imprime la tabla debajo de los goles por fecha.

## Estándares que aplican
- SQL: palabras clave en `MAYÚSCULA`, una cláusula por línea, columnas explícitas (sin `SELECT *`), alias con `AS`, `NULL` explícito, máximo 25 líneas.
- Python: `snake_case`, type hints y docstring de una línea en `posiciones`, funciones de hasta 20 líneas, sin pandas ni dependencias nuevas, sin SQL embebido.
- Tests: `test_ca<N>_<frase>` en `datos/tests/test_liga.py` (datos inventados para casos borde) y un E2E con `hu1` en `datos/tests/test_e2e.py`, sin modificar tests existentes.

## Riesgos y casos borde
- Partido con un solo campo de gol en `NULL`: filtrar ambas columnas con `IS NOT NULL` evita contar medio partido o sumar `NULL`.
- Equipo que solo tiene partidos sin jugar: queda excluido antes de agrupar.
- Orden de desempate en `data/partidos.csv`: 4 equipos con 4 puntos (`boca-unidos`, `sportivo`, `camba-cua`, `mandiyu`); `camba-cua` y `mandiyu` empatan en `dg` (`+1`) y se definen por `gf`.
- No romper `test_el_script_corre_de_punta_a_punta`: conservar las líneas `Fecha X: Y goles` en la salida estándar.