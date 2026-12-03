"""Лабораторная 5, задача 15.

Ищем все строки, в которых встречается слово "java",
и выводим их вместе с номером строки в файле.
"""
from pathlib import Path

SOURCE = Path(__file__).with_name("mailbox.txt")
RESULT = Path(__file__).with_name("output15.txt")
KEYWORD = "java"


def find_lines(path: Path, keyword: str) -> list[tuple[int, str]]:
    with path.open(encoding="utf-8") as mailbox:
        return [
            (number, line.rstrip("\n"))
            for number, line in enumerate(mailbox, start=1)
            if keyword in line
        ]


def main() -> None:
    found = find_lines(SOURCE, KEYWORD)
    lines = [f"{number:>5}: {text}" for number, text in found]
    lines.append(f"Найдено строк со словом '{KEYWORD}': {len(found)}")

    report = "\n".join(lines)
    print(report)
    RESULT.write_text(report + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
