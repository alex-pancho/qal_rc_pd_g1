"""Журнал спостереження."""

from datetime import date
from .minerals import get_mineral

_journal: list[dict] = []


def record(researcher: str, mineral_name: str, note: str) -> str:
    if get_mineral(mineral_name) is None:
        return f"Мінерал '{mineral_name}' не зареєстровано. Спочатку додайте його до каталогу"

    _journal.append(
        {
            "researcher": researcher,
            "mineral": mineral_name,
            "note": note,
            "date": date.today(),
        }
    )
    return f"Спостереження записано: {researcher} ---> {mineral_name}"


def get_observations(mineral_name: str | None = None) -> list[dict]:
    if not _journal:
        return []
    if mineral_name is None:
        return list(_journal)
    return [obs for obs in _journal if obs["mineral"] == mineral_name]