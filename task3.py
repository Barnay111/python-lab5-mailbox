"""Лабораторная 5, задача 3.

Считаем, сколько писем лежит в mailbox.txt.
Каждое письмо в архиве начинается со строки вида "From адрес дата".
"""
from pathlib import Path

SOURCE = Path(__file__).with_name("mailbox.txt")
RESULT = Path(__file__).with_name("output.txt")


def count_messages(path: Path) -> int:
    with path.open(encoding="utf-8") as mailbox:
        return sum(1 for line in mailbox if line.startswith("From "))


def main() -> None:
    total = count_messages(SOURCE)
    print(f"Писем в архиве: {total}")
    RESULT.write_text(f"{total}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
