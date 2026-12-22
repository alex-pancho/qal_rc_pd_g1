"""Точка входу пакета vernadsky_lab."""

from vernadsky_lab import mineral_report, record, register_mineral, summary


def main() -> None:
    print("=== Лабораторія Вернадського ===\n")

    print("Реєстрація мінералів:")
    print(register_mineral("Берил", "Be₃Al₂Si₆O₁₈", 8, "Урал", 1798))
    print(register_mineral("Кварц", "SiO₂", 7, "Урал", 1845))
    print(register_mineral("Кварц", "SiO₂", 7, "Урал", 1845))

    print("\nЗапис спостережень:")
    print(record("Вернадський", "Берил", "характерний шестигранний призм"))
    print(record("Ферсман", "Кварц", "прозорий, без включень"))
    print(record("Вернадський", "Кварц", "виражена кристалічна решітка"))
    print(record("Малахіт", "Малахіт", "спроба запису без реєстрації"))

    print("\n=== Загальне зведення ===")
    print(summary())

    print()
    print(mineral_report("Кварц"))


if __name__ == "__main__":
    main()