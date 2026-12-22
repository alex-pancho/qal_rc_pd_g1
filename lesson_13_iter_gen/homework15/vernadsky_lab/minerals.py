"""Каталог мінералів."""

MINERAL_CATALOG: dict[str, dict] = {
    "Алмаз": {"formula": "C", "hardness": 10, "origin": "ПАР", "discovered": 1797},
    "Корунд": {"formula": "Al2O3", "hardness": 9, "origin": "Індія", "discovered": 1725},
    "Топаз": {"formula": "Al2SiO4(F,OH)2", "hardness": 8, "origin": "Німеччина", "discovered": 1737},
    "Гранат": {"formula": "Mg3Al3(SiO4)3", "hardness": 7, "origin": "Чехія", "discovered": 1505},
    "Гіпс": {"formula": "CaSO4·2H2O", "hardness": 2, "origin": "Україна", "discovered": 1750},
}


def get_mineral(name: str) -> dict | None:
    return MINERAL_CATALOG.get(name)


def register_mineral(name: str, formula: str, hardness: int, origin: str, discovered: int) -> str:
    if name in MINERAL_CATALOG:
        return f"Цей мінерал '{name}' вже зареєстровано в каталозі"
    if not (1 <= hardness <= 10):
        return "Некоректна твердість: має бути від 1 до 10"

    MINERAL_CATALOG[name] = {
        "formula": formula,
        "hardness": hardness,
        "origin": origin,
        "discovered": discovered,
    }
    return f"Мінерал '{name}' додано до каталогу"