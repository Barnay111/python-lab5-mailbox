"""Лабораторная 5, задача 3.

Считаем, сколько писем лежит в mailbox.txt.
Каждое письмо в архиве начинается со строки вида "From адрес дата".
"""
from pathlib import Path

SOURCE = Path(__file__).with_name("mailbox.txt")
RESULT = Path(__file__).with_name("output3.txt")


def count_messages(path: Path) -> int:
    with path.open(encoding="utf-8") as mailbox:
        return sum(1 for line in mailbox if line.startswith("From "))


def main() -> None:
    report = f"Писем в архиве: {count_messages(SOURCE)}"
    print(report)
    RESULT.write_text(report + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
