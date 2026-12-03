"""Лабораторная 5, задача 5.

Достаём из заголовков X-DSPAM-Confidence оценки спам-фильтра,
сохраняем их в файл и в конце считаем среднее.
"""
from pathlib import Path

SOURCE = Path(__file__).with_name("mailbox.txt")
RESULT = Path(__file__).with_name("output5.txt")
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
    lines = [f"{value:.4f}" for value in values]
    if values:
        average = sum(values) / len(values)
        lines.append(f"Значений: {len(values)}, среднее: {average:.4f}")
    else:
        lines.append("Заголовков X-DSPAM-Confidence не найдено")

    report = "\n".join(lines)
    print(report)
    RESULT.write_text(report + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
