"""Лабораторная 5, задача 5.

Достаём из заголовков X-DSPAM-Confidence оценки спам-фильтра,
сохраняем их в output.txt, а в консоли дополнительно показываем среднее.
"""
from pathlib import Path

SOURCE = Path(__file__).with_name("mailbox.txt")
RESULT = Path(__file__).with_name("output.txt")
HEADER = "X-DSPAM-Confidence:"


def read_confidences(path: Path) -> list[float]:
    values = []
    with path.open(encoding="utf-8") as mailbox:
        for line in mailbox:
            if not line.startswith(HEADER):
                continue
            _, _, number = line.partition(":")
            values.append(float(number))
    return values


def main() -> None:
    values = read_confidences(SOURCE)
    report = "\n".join(f"{value:.4f}" for value in values)
    print(report)
    RESULT.write_text(report + "\n", encoding="utf-8")
    if values:
        print(f"Значений: {len(values)}, среднее: {sum(values) / len(values):.4f}")


if __name__ == "__main__":
    main()
