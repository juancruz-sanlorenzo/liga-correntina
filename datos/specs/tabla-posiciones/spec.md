# Tabla de posiciones

**Módulo:** `datos`
**Estado:** implementada

## Problema
Se necesita obtener la tabla de posiciones del torneo a partir de los partidos cargados en SQLite desde `data/partidos.csv`, contemplando partidos sin jugar y un criterio de desempate explícito.

## Decisiones
- Puntaje: 3 puntos por victoria, 1 por empate y 0 por derrota.
- Columnas devueltas en orden: `equipo`, `pj`, `pg`, `pe`, `pp`, `gf`, `gc`, `dg`, `pts`.
- Orden y desempate: `pts DESC`, `dg DESC`, `gf DESC`, `equipo ASC`.
- Partidos sin jugar: se excluye toda fila donde `goles_local` o `goles_visitante` sea `NULL`; un equipo sin partidos jugados no aparece.
- Salida de `py liga.py`: mantiene `Fecha X: Y goles` arriba y agrega la tabla de posiciones debajo.
- Contrato Python: `posiciones(base)` en `liga.py`, con type hints y docstring de una línea, delegando en `consultar(base, "posiciones")` y devolviendo `list[tuple]`.
- Supuesto menor: si no hay partidos jugados, `posiciones(base)` devuelve una lista vacía `[]`.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | Usuario de la liga | Ver la tabla de posiciones ordenada con los partidos jugados | Conocer el rendimiento y el puesto de cada equipo |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | Los partidos de `data/partidos.csv` cargados en SQLite | Ejecuto `posiciones(base)` | Devuelve 8 filas con `(equipo, pj, pg, pe, pp, gf, gc, dg, pts)` usando 3/1/0 puntos |
| CA-2 | HU-1 | Equipos empatados en puntos o diferencia de gol | Ejecuto `posiciones(base)` | Ordena por `pts DESC, dg DESC, gf DESC, equipo ASC` |
| CA-3 | HU-1 | Un partido con `goles_local` o `goles_visitante` en `NULL` | Ejecuto `posiciones(base)` | Ese partido no suma `pj`, goles ni puntos |
| CA-4 | HU-1 | Un equipo con solo partidos `NULL` o una base sin partidos jugados | Ejecuto `posiciones(base)` | El equipo no aparece (o devuelve `[]` si no hay partidos jugados) |

## Fuera de alcance
- Filtros por fecha o rango de fechas.
- Desglose de estadísticas como local y visitante.
- Validación de CSV mal formado o goles negativos.
- Modificar `data/partidos.csv` o los tests existentes.