"""Лабораторная 5, задача 3: количество писем в mailbox.txt.

Письмо начинается со служебной строки "From адрес дата".
"""
from mailbox_core import CountMatching, run_task

COUNT_MESSAGES = CountMatching(lambda line: line.startswith("From "), title="Писем в архиве")

if __name__ == "__main__":
    run_task(COUNT_MESSAGES)
