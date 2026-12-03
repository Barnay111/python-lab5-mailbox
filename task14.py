"""Лабораторная 5, задача 14.

Считаем, сколько всего строк в mailbox.txt
(файл читается построчно, целиком в память не загружается).
"""
from pathlib import Path

SOURCE = Path(__file__).with_name("mailbox.txt")
RESULT = Path(__file__).with_name("output.txt")


def count_lines(path: Path) -> int:
    total = 0
    with path.open(encoding="utf-8") as mailbox:
        for total, _ in enumerate(mailbox, start=1):
            pass
    return total


def main() -> None:
    total = count_lines(SOURCE)
    print(f"Строк в файле: {total}")
    RESULT.write_text(f"{total}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
