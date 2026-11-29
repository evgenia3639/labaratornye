
#Предметная область: видеокурсы.
#Поле amount: количество уроков в курсе.


from typing import Any


def totals_by_category(records: list[dict[str, Any]]) -> dict[str, int]:
    totals: dict[str, int] = {}
    for record in records:
        category = record["category"]
        amount = record["amount"]
        totals[category] = totals.get(category, 0) + amount
    return totals


def titles_in_category(records: list[dict[str, Any]], category: str) -> list[str]:
    return [record["title"] for record in records if record["category"] == category]


# Данные варианта 5: видеокурсы
# Три категории: "программирование", "дизайн", "аналитика".
# Категория "программирование" повторяется (3 записи), всего 6 записей.
records = [
    {"title": "Python с нуля",            "category": "программирование", "amount": 24},
    {"title": "Веб-разработка на Django", "category": "программирование", "amount": 18},
    {"title": "SQL для аналитика",        "category": "аналитика",        "amount": 12},
    {"title": "UX/UI: основы",            "category": "дизайн",           "amount": 15},
    {"title": "Алгоритмы и структуры",    "category": "программирование", "amount": 30},
    {"title": "Power BI: визуализация",   "category": "аналитика",        "amount": 10},
]


def print_summary(records: list[dict[str, Any]]) -> None:
    totals = totals_by_category(records)
    print("Сводка по категориям (по алфавиту):")
    for category in sorted(totals):
        print(f"  {category}: {totals[category]} уроков")


def main() -> None:
    print_summary(records)

    # 2. Поиск по категории, введённой пользователем
    category = input("\nВведите категорию для поиска: ").strip()
    found = titles_in_category(records, category)
    if found:
        print(f"Курсы в категории «{category}»:")
        for title in found:
            print(f"  - {title}")
    else:
        print(f"Категория «{category}» не найдена: {found}")


if __name__ == "__main__":
    main()