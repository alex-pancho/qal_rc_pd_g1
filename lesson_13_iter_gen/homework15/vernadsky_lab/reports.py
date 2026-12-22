"""Звіти лабораторії."""

from collections import Counter
from .minerals import MINERAL_CATALOG
from .observations import get_observations


def summary() -> str:
    obs_all = get_observations()
    lines = [
        f"Мінералів у каталозі: {len(MINERAL_CATALOG)}",
        f"Спостережень у журналі: {len(obs_all)}",
    ]
    if not obs_all:
        lines.append("Спостережень ще немає")
    else:
        counts = Counter(obs["researcher"] for obs in obs_all)
        leader, total = counts.most_common(1)[0]
        lines.append(f"Найактивніший дослідник: {leader} ({total} записи)")
    return "\n".join(lines)


def mineral_report(name: str) -> str:
    mineral = MINERAL_CATALOG.get(name)
    if mineral is None:
        return f"Мінерал '{name}' відсутній у каталозі"

    obs_list = get_observations(name)
    obs_lines = [
        f"  [{o['date'].isoformat()}] {o['researcher']}: {o['note']}"
        for o in obs_list
    ]
    obs_block = "\n".join(obs_lines) if obs_lines else "  Записів немає"

    return (
        f"=== Звіт: {name} ===\n"
        f"Формула: {mineral['formula']} | Твердість: {mineral['hardness']} | "
        f"Походження: {mineral['origin']} | Відкрито: {mineral['discovered']}\n"
        f"Спостереження:\n{obs_block}"
    )