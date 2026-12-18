from liga import cargar, goles_por_fecha
import sqlite3

import liga


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def _crear_base(partidos: list[tuple]) -> sqlite3.Connection:
    """Crea una base SQLite en memoria con partidos de prueba."""
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", partidos)
    return base


def test_ca1_calcula_posiciones_desde_csv():
    # Dado
    base = cargar()
    # Cuando
    resultado = liga.posiciones(base)
    # Entonces
    assert resultado == [
        ("boca-unidos", 2, 1, 1, 0, 4, 1, 3, 4),
        ("sportivo", 2, 1, 1, 0, 3, 1, 2, 4),
        ("camba-cua", 2, 1, 1, 0, 4, 3, 1, 4),
        ("mandiyu", 2, 1, 1, 0, 2, 1, 1, 4),
        ("alvear", 2, 1, 0, 1, 1, 3, -2, 3),
        ("boca", 2, 0, 2, 0, 3, 3, 0, 2),
        ("river", 2, 0, 0, 2, 1, 3, -2, 0),
        ("curupay", 2, 0, 0, 2, 0, 3, -3, 0),
    ]


def test_ca2_ordena_por_criterios_de_desempate():
    # Dado
    base = _crear_base([
        (1, "beta", "gamma", 1, 0), (1, "alfa", "delta", 1, 0),
        (1, "norte", "sur", 3, 2), (1, "este", "oeste", 2, 0),
    ])
    # Cuando
    resultado = liga.posiciones(base)
    # Entonces
    assert resultado == [
        ("este", 1, 1, 0, 0, 2, 0, 2, 3),
        ("norte", 1, 1, 0, 0, 3, 2, 1, 3),
        ("alfa", 1, 1, 0, 0, 1, 0, 1, 3),
        ("beta", 1, 1, 0, 0, 1, 0, 1, 3),
        ("sur", 1, 0, 0, 1, 2, 3, -1, 0),
        ("delta", 1, 0, 0, 1, 0, 1, -1, 0),
        ("gamma", 1, 0, 0, 1, 0, 1, -1, 0),
        ("oeste", 1, 0, 0, 1, 0, 2, -2, 0),
    ]


def test_ca3_ignora_partidos_con_goles_nulos():
    # Dado
    base = _crear_base([
        (1, "norte", "sur", 2, 0),
        (2, "norte", "sur", None, 3),
        (3, "norte", "sur", 1, None),
        (4, "norte", "sur", None, None),
    ])
    # Cuando
    resultado = liga.posiciones(base)
    # Entonces
    assert resultado == [
        ("norte", 1, 1, 0, 0, 2, 0, 2, 3),
        ("sur", 1, 0, 0, 1, 0, 2, -2, 0),
    ]


def test_ca4_excluye_equipos_sin_partidos_jugados():
    # Dado
    base = _crear_base([
        (1, "alfa", "beta", None, None),
        (2, "beta", "gamma", None, 1),
    ])
    # Cuando
    resultado = liga.posiciones(base)
    # Entonces
    assert resultado == []