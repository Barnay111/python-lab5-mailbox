"""Тесты задач на маленьком «почтовом ящике» в памяти — без чтения файлов.

Это возможно благодаря DIP: TaskRunner принимает любой источник и приёмник.
"""
from mailbox_core import TaskRunner
from task3 import COUNT_MESSAGES
from task5 import CONFIDENCES
from task14 import COUNT_LINES
from task15 import JAVA_LINES

MAILBOX = [
    "From alice@example.com Sat Jan  5 09:14:16 2008",
    "From: alice@example.com",
    "X-DSPAM-Confidence: 0.8475",
    "src/java/App.java",
    "From bob@test.org Fri Jan  4 18:10:48 2008",
    "From: bob@test.org",
    "X-DSPAM-Confidence: 0.6178",
]


class MemorySource:
    def __init__(self, lines):
        self._lines = lines

    def lines(self):
        return list(self._lines)


class MemorySink:
    def __init__(self):
        self.summary, self.items = None, None

    def write(self, summary, items):
        self.summary, self.items = summary, list(items)


def run(extractor):
    sink = MemorySink()
    TaskRunner(MemorySource(MAILBOX), [sink]).run(extractor)
    return sink


def test_task3_counts_messages():
    assert run(COUNT_MESSAGES).items == ["2"]


def test_task5_reads_confidences():
    assert run(CONFIDENCES).items == ["0.8475", "0.6178"]


def test_task14_counts_all_lines():
    assert run(COUNT_LINES).items == [str(len(MAILBOX))]


def test_task15_finds_java_lines():
    sink = run(JAVA_LINES)
    assert sink.items == ["src/java/App.java"]
    assert sink.summary == "Строк со словом java: 1"
