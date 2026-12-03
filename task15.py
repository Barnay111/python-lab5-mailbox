"""Лабораторная 5, задача 15.

Ищем все строки, в которых встречается слово "java",
сохраняем их в output.txt, а в консоли показываем ещё и номер строки.
"""
from pathlib import Path

SOURCE = Path(__file__).with_name("mailbox.txt")
RESULT = Path(__file__).with_name("output.txt")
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
    for number, text in found:
        print(f"{number:>5}: {text}")
    print(f"Найдено строк со словом '{KEYWORD}': {len(found)}")
    RESULT.write_text("".join(text + "\n" for _, text in found), encoding="utf-8")


if __name__ == "__main__":
    main()
