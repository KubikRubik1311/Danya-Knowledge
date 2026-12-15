"""Пример загрузчика базы знаний Danya GPT.

Читает все knowledge/concepts_*.txt рядом с корнем репозитория.
Формат каждой записи: понятие - значение.
"""

from pathlib import Path


def load_knowledge(root: str | Path) -> dict[str, str]:
    root = Path(root)
    knowledge_dir = root / "knowledge"
    result: dict[str, str] = {}

    for file_path in sorted(knowledge_dir.glob("concepts_*.txt")):
        with file_path.open("r", encoding="utf-8") as file:
            for line_number, raw_line in enumerate(file, start=1):
                line = raw_line.strip()

                if not line or line.startswith("#"):
                    continue

                term, separator, definition = line.partition(" - ")
                if not separator:
                    raise ValueError(
                        f"Неверная строка: {file_path}:{line_number}"
                    )

                term = term.strip()
                definition = definition.strip()

                if not term or not definition:
                    raise ValueError(
                        f"Пустое понятие или значение: "
                        f"{file_path}:{line_number}"
                    )

                if term in result:
                    raise ValueError(f"Дубликат понятия: {term}")

                result[term] = definition

    return result


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parents[1]
    knowledge = load_knowledge(base_dir)
    print(f"Загружено понятий: {len(knowledge)}")
    print("Пример:", next(iter(knowledge.items()), "База пока пуста"))
