# Tareas: Tabla de posiciones

**Módulo:** `datos`
**Plan:** `plan.md`

Marcá `[x]` al terminar cada una. Orden fijo: rojo, verde, prueba humana, E2E, cierre.
Los unitarios se escriben **antes** del código (T1). Los E2E se escriben **después** del OK de la persona (T4), nunca antes.

- [x] T1 **Rojo** (testeador): agregar 4 tests en `datos/tests/test_liga.py` (`test_ca1_...` a `test_ca4_...`) sin tocar el test existente. Correr `py -m pytest -m "not e2e"` y verificar que fallen porque falta `posiciones`.
- [x] T2 **Verde** (codeador): crear `datos/sql/posiciones.sql` y agregar `posiciones(base)` + salida en `__main__` en `datos/liga.py`. Correr `py -m pytest -m "not e2e"` y verificar que pasen. Indicar cómo probar a mano.
- [x] T3 **Prueba humana** (persona): ejecutar `py liga.py` dentro de `datos/` y dar el OK. **PARAR hasta el OK.** Solo la persona marca esta tarea.
- [x] T4 **E2E** (testeador): agregar 1 test con `@pytest.mark.e2e` y `hu1` en el nombre dentro de `datos/tests/test_e2e.py` sin tocar el existente. Correr `py -m pytest -m e2e` y verificar que pase.
- [x] T5 **Cierre y documentación** (codeador): agregar en `datos/README.md` qué hace `posiciones` y cómo probarlo, pasar `spec.md` a `implementada` y dar resumen final (menos de 8 líneas).