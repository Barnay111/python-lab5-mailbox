"""Лабораторная 5, задача 14.

Считаем, сколько всего строк в mailbox.txt
(файл читается построчно, целиком в память не загружается).
"""
from pathlib import Path

SOURCE = Path(__file__).with_name("mailbox.txt")
RESULT = Path(__file__).with_name("output14.txt")


def count_lines(path: Path) -> int:
    total = 0
    with path.open(encoding="utf-8") as mailbox:
        for total, _ in enumerate(mailbox, start=1):
            pass
    return total


def main() -> None:
    report = f"Строк в файле: {count_lines(SOURCE)}"
    print(report)
    RESULT.write_text(report + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
