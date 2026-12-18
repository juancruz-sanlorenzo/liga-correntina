# Revisión: Tabla de posiciones

Revisión estática contra `spec.md`, `plan.md`, `tasks.md` y los estándares (`docs/estandares/general.md` y `docs/estandares/datos.md`). Los resultados de tests citados corresponden a las ejecuciones previas de T1, T2 y T4.

## Resumen del revisor

- **HU-1:** cumplida (`test_hu1_muestra_tabla_de_posiciones_ordenada` en `datos/tests/test_e2e.py`).
- **CA-1 a CA-4:** cumplidos (`test_ca1_...` a `test_ca4_...` en `datos/tests/test_liga.py`).
- **T3 (prueba humana):** realizada y marcada `[x]` antes de escribir el E2E (T4).
- **tasks.md:** T1 a T5 marcadas `[x]`, coherentes con los archivos generados y `spec.md` en `implementada`.
- **Casos borde sin test automático:** base mixta (equipos con partidos jugados junto a un equipo con solo `NULL`), empate `0-0` aislado, CSV vacío y datos mal formados (estos últimos fuera de alcance).
- **Código solo para tests:** no hay hacks ni valores hardcodeados en `posiciones.sql` ni en `liga.py`.
- **Alcance:** cambios acotados a `datos/` (`README.md`, `liga.py`, `sql/posiciones.sql`, `tests/test_liga.py`, `tests/test_e2e.py`, `specs/tabla-posiciones/`), sin tocar tests existentes ni `data/partidos.csv`.

## Historias

- **HU-1 (ver tabla de posiciones ordenada):** cumplida. `test_hu1_muestra_tabla_de_posiciones_ordenada` ejecuta `datos/liga.py` como subproceso y valida el encabezado y las 8 filas ordenadas en `stdout` (`2 passed, 5 deselected` junto al E2E preexistente). Depende del archivo semilla `data/partidos.csv`.

## Criterios de aceptación

- **CA-1:** cumplido (`test_ca1_calcula_posiciones_desde_csv`). Valida las 8 filas, las 9 columnas `(equipo, pj, pg, pe, pp, gf, gc, dg, pts)` y el puntaje 3/1/0 sobre `data/partidos.csv`.
- **CA-2:** cumplido (`test_ca2_ordena_por_criterios_de_desempate`). Con datos inventados ejercita `pts DESC`, `dg DESC`, `gf DESC` y `equipo ASC` (`alfa`/`beta` y `delta`/`gamma`).
- **CA-3:** cumplido (`test_ca3_ignora_partidos_con_goles_nulos`). Cubre `(None, 3)`, `(1, None)` y `(None, None)` dejando solo el partido válido.
- **CA-4:** cumplido parcialmente en escenarios (`test_ca4_excluye_equipos_sin_partidos_jugados`). Verifica que una base con solo partidos `NULL` devuelve `[]`, pero no prueba una base mixta donde un equipo sí jugó y otro solo tiene `NULL`.

## Estándares (`general.md` y `datos.md`)

- **Tamaños:** cumplen todos los límites (`posiciones.sql`: 22/25 líneas, `liga.py`: 52/150, `test_liga.py`: 87/200, `test_e2e.py`: 35/200). Funciones dentro de los máximos de 20 líneas y 3 parámetros.
- **Arquitectura:** SQL separado en `sql/posiciones.sql`, `posiciones(base)` en `liga.py` solo delega en `consultar(base, "posiciones")`, SQLite en memoria y sin dependencias nuevas. Aunque `general.md` habla de un archivo de código por tarea, `datos.md` y `datos/README.md` prevalecen y exigen separar SQL y Python.
- **SQL:** palabras clave en `MAYÚSCULA`, columnas explícitas (sin `SELECT *`; usa `COUNT(*)` para contar filas), alias con `AS`, `NULL` tratado explícitamente en ambas ramas del `UNION ALL` y desempate alineado con la spec. Observación menor: las condiciones `AND` del `WHERE` y las columnas del `SELECT` del CTE están en una misma línea (si se separan, sigue cerca del límite de 25 líneas).
- **Python:** `snake_case`, `pathlib.Path`, type hints y docstring de una línea en `posiciones`. Observación menor: `list[tuple]` no detalla los tipos internos de la tupla. Las funciones preexistentes de `liga.py` no se modificaron para respetar el alcance.
- **Tests:** nombres `test_ca<N>_<frase>`, estructura Dado/Cuando/Entonces, sin `if`/`for` en tests, tests independientes y sin modificar los tests existentes. Se respeta un solo E2E nuevo para la tarea. Observación menor en `test_liga.py`: importa `from liga import cargar, goles_por_fecha` y también `import liga`, y `import sqlite3` quedó después del import local.
- **Datos inventados:** `CA-2`, `CA-3` y `CA-4` usan nombres inventados; `CA-1` y `HU-1` usan el `data/partidos.csv` provisto por el repositorio del bootcamp.
- **Consistencia con el ejemplo base:** `sql/goles_por_fecha.sql` filtra solo `goles_local IS NOT NULL`, mientras que `sql/posiciones.sql` filtra ambas columnas (`goles_local` y `goles_visitante`) conforme a la spec.

## Casos borde sin test automático

- Base mixta con equipos con partidos jugados y un equipo con solo partidos `NULL`.
- Empate `0-0` como caso aislado (la lógica `CASE` lo contempla como empate de 1 punto).
- Tabla `partidos` vacía (0 filas en vez de solo filas con `NULL`).
- Mismo equipo como local y visitante, goles negativos, CSV mal formado y filtros por fecha (fuera de alcance en `spec.md`).

## Riesgos

- `CA-1` y el E2E de `HU-1` dependen de `data/partidos.csv`; si cambia el seed, fallan aunque la consulta sea correcta.
- No hay evidencia en el historial de Git del orden temporal entre T3 y T4 porque los commits los hace el usuario al cierre.

## Pendiente (opcional, no bloqueante)

- Si se quisiera reforzar aún más los tests y el estilo sin cambiar el comportamiento: sumar un caso mixto en `CA-4`, ordenar/unificar los imports de `datos/tests/test_liga.py`, detallar el tipo de retorno de `posiciones` y partir el `WHERE` en `datos/sql/posiciones.sql` (verificando que no pase de 25 líneas).