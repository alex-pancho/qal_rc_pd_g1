"""Допоміжні функції."""

from .minerals import MINERAL_CATALOG


def hardest_minerals(n: int = 3) -> list[str]:
    ranked = sorted(
        MINERAL_CATALOG.items(),
        key=lambda item: item[1]["hardness"],
        reverse=True,
    )
    return [name for name, _ in ranked[:n]]


def search_by_origin(origin_keyword: str) -> list[str]:
    key = origin_keyword.lower()
    return [
        name for name, info in MINERAL_CATALOG.items()
        if key in info["origin"].lower()
    ]