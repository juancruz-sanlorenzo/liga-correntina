import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent.parent / "liga.py"


@pytest.mark.e2e
def test_el_script_corre_de_punta_a_punta():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    assert "Fecha 1: 10 goles" in salida.stdout


@pytest.mark.e2e
def test_hu1_muestra_tabla_de_posiciones_ordenada():
    # Dado
    comando = [sys.executable, str(SCRIPT)]
    # Cuando
    salida = subprocess.run(comando, capture_output=True, text=True, check=True)
    # Entonces
    tabla_esperada = (
        "Equipo | PJ | PG | PE | PP | GF | GC | DG | Pts\n"
        "boca-unidos | 2 | 1 | 1 | 0 | 4 | 1 | 3 | 4\n"
        "sportivo | 2 | 1 | 1 | 0 | 3 | 1 | 2 | 4\n"
        "camba-cua | 2 | 1 | 1 | 0 | 4 | 3 | 1 | 4\n"
        "mandiyu | 2 | 1 | 1 | 0 | 2 | 1 | 1 | 4\n"
        "alvear | 2 | 1 | 0 | 1 | 1 | 3 | -2 | 3\n"
        "boca | 2 | 0 | 2 | 0 | 3 | 3 | 0 | 2\n"
        "river | 2 | 0 | 0 | 2 | 1 | 3 | -2 | 0\n"
        "curupay | 2 | 0 | 0 | 2 | 0 | 3 | -3 | 0"
    )
    assert tabla_esperada in salida.stdout