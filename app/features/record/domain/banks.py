"""Emparejar los nombres de bancos de electivas entre Cursum y el pensum oficial.

Las dos fuentes escriben distinto el mismo banco: "ELECTIVAS: PRÁCTICA ACADÉMICA"
frente a "PRÁCTICA ACADÉMICA", "VERSION 4" frente a "V4", o el nombre cortado a
50 caracteres. Sin emparejar, el banco queda con mínimo 0 y parece cumplido.
"""

import re
from collections.abc import Iterable, Mapping
from typing import Final

from app.features.record.domain.homologation import normalize_name

# Ancho al que el pensum oficial corta los nombres de banco.
TRUNCATED_LENGTH: Final = 50


def bank_key(name: str) -> str:
    """Clave para comparar nombres de banco entre fuentes."""
    without_prefix = name.split(":", 1)[1] if ":" in name else name
    key = normalize_name(without_prefix)
    return re.sub(r"\bVERSION (\d+)\b", r"V\1", key)


def _match(official: str, cursum_names: Iterable[str]) -> str | None:
    key = bank_key(official)
    exact = [n for n in cursum_names if bank_key(n) == key]
    if exact:
        return exact[0]
    if len(official.strip()) < TRUNCATED_LENGTH:
        return None
    # Nombre cortado: solo si el prefijo lleva a un único banco.
    prefixed = [n for n in cursum_names if bank_key(n).startswith(key)]
    return prefixed[0] if len(prefixed) == 1 else None


def align_bank_names(minimums: Mapping[str, int], cursum_names: Iterable[str]) -> dict[str, int]:
    """Mínimos oficiales con el nombre del banco en Cursum cuando hay pareja.

    Los que no tienen pareja conservan su nombre: cuentan para detectar los
    énfasis alternativos aunque Cursum no traiga materias de ese banco."""
    names = sorted(set(cursum_names))
    aligned: dict[str, int] = {}
    for official, minimum in minimums.items():
        aligned[_match(official, names) or official] = minimum
    return aligned
