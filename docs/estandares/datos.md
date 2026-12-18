# Estándares: datos/

Stack: Python, SQL (SQLite), pytest. Además de [general.md](general.md).

## Nombres

| Qué | Formato | Ejemplo |
|---|---|---|
| Módulos Python | `snake_case.py` | `liga.py` |
| Funciones y variables | `snake_case` | `goles_por_fecha` |
| Constantes | `UPPER_SNAKE_CASE` | `RAIZ` |
| Consultas SQL | `sql/<nombre_consulta>.sql` | `goles_por_fecha.sql` |
| CSV | `data/<plural>.csv` | `partidos.csv` |
| Tablas y columnas SQL | `snake_case`, plural la tabla | `partidos`, `goles_local` |
| Tests | `tests/test_<tema>.py` | `test_liga.py` |
| Funciones de test | `test_ca<N>_<frase>` | `test_ca1_suma_goles_por_fecha` |
| E2E | `tests/test_e2e.py`, `@pytest.mark.e2e` | |

## Arquitectura

```text
liga.py       cargar (CSV -> SQLite) y consultar (ejecuta sql/<nombre>.sql)
sql/          una consulta por archivo
data/         CSV de ejemplo
tests/        pytest
```

- El SQL vive en `sql/`, nunca como string largo dentro de Python.
- Una función Python por consulta, que solo llama a `consultar`.
- Base SQLite en memoria; el CSV es la fuente.
- Sin pandas ni dependencias nuevas.
- Mantener separadas la carga de datos y la ejecución de consultas.
- No duplicar lógica de negocio entre Python y SQL.

## SQL

- Palabras clave en MAYÚSCULA, una cláusula por línea.
- Siempre columnas explícitas; prohibido `SELECT *`.
- Siempre alias con `AS`.
- Parámetros con `?`, nunca concatenar strings.
- Partidos sin jugar tienen goles `NULL`: se tratan explícitamente.
- Consulta: máximo 25 líneas.
- Usar agregaciones adecuadas para evitar contar registros duplicados.
- Los valores nulos deben tratarse según el significado de cada dato.
- Los resultados deben tener un orden explícito cuando la salida requiera orden.
- No introducir reglas de desempate o criterios deportivos que no estén definidos en la especificación.

## Python

- Type hints en funciones nuevas.
- Docstring de una línea en funciones públicas.
- `pathlib.Path`, no concatenar rutas con strings.
- Evitar lógica SQL dentro de las funciones Python.
- No incorporar dependencias externas sin necesidad y autorización.
- Mantener las funciones dentro de los límites establecidos en `general.md`.

## Tests

- pytest.
- Un test por criterio de aceptación, identificado mediante su ID.
- Verificar resultados correctos y casos límite relevantes.
- Incluir casos con datos nulos cuando corresponda.
- No depender de datos externos ni del orden de ejecución de otros tests.
- No modificar tests existentes para hacerlos pasar.
- Comandos:
  - `python -m pytest -m "not e2e"`
  - `python -m pytest -m e2e`