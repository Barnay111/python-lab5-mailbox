from __future__ import annotations

import re
from abc import ABC, abstractmethod
from collections import Counter
from pathlib import Path
from typing import Callable, Protocol, Sequence


class LineSource(Protocol):
    def lines(self) -> list[str]: ...


class ResultSink(Protocol):
    def write(self, summary: str, items: Sequence[str]) -> None: ...


class Extractor(ABC):
    title = "Найдено"

    @abstractmethod
    def extract(self, lines: Sequence[str]) -> list[str]: ...

    def summary(self, items: Sequence[str]) -> str:
        return f"{self.title}: {len(items)}"


class TextFileSource:
    def __init__(self, path: Path, encoding: str = "utf-8") -> None:
        self._path = path
        self._encoding = encoding

    def lines(self) -> list[str]:
        return self._path.read_text(encoding=self._encoding).splitlines()


class ConsoleSink:
    def write(self, summary: str, items: Sequence[str]) -> None:
        print(summary)
        for item in items:
            print(item)


class TextFileSink:
    def __init__(self, path: Path, encoding: str = "utf-8") -> None:
        self._path = path
        self._encoding = encoding

    def write(self, summary: str, items: Sequence[str]) -> None:
        self._path.write_text("".join(f"{item}\n" for item in items), encoding=self._encoding)


class CountMatching(Extractor):
    def __init__(self, predicate: Callable[[str], bool], title: str) -> None:
        self._predicate = predicate
        self.title = title

    def extract(self, lines: Sequence[str]) -> list[str]:
        return [str(sum(1 for line in lines if self._predicate(line)))]

    def summary(self, items: Sequence[str]) -> str:
        return f"{self.title}: {items[0]}"


class LinesContaining(Extractor):
    def __init__(self, needle: str, title: str) -> None:
        self._needle = needle
        self.title = title

    def extract(self, lines: Sequence[str]) -> list[str]:
        return [line for line in lines if self._needle in line]


class HeaderValue(Extractor):
    def __init__(self, header: str, title: str) -> None:
        self._prefix = header if header.endswith(":") else header + ":"
        self.title = title

    def extract(self, lines: Sequence[str]) -> list[str]:
        return [
            line.partition(":")[2].strip()
            for line in lines
            if line.startswith(self._prefix)
        ]


class RegexExtractor(Extractor):
    def __init__(
        self,
        pattern: str,
        title: str,
        line_filter: Callable[[str], bool] = lambda line: True,
    ) -> None:
        self._pattern = re.compile(pattern)
        self._line_filter = line_filter
        self.title = title

    def extract(self, lines: Sequence[str]) -> list[str]:
        return [
            found
            for line in lines
            if self._line_filter(line)
            for found in self._pattern.findall(line)
        ]


class UniqueCounted(Extractor):
    def __init__(
        self,
        inner: Extractor,
        title: str,
        sort_key: Callable[[str], object] | None = None,
    ) -> None:
        self._inner = inner
        self._sort_key = sort_key
        self.title = title

    def extract(self, lines: Sequence[str]) -> list[str]:
        counts = Counter(self._inner.extract(lines))
        if self._sort_key is None:
            ordered = [value for value, _ in counts.most_common()]
        else:
            ordered = sorted(counts, key=self._sort_key)
        width = max(map(len, ordered), default=0)
        return [f"{value:<{width}}  {counts[value]}" for value in ordered]


class TaskRunner:
    def __init__(self, source: LineSource, sinks: Sequence[ResultSink]) -> None:
        self._source = source
        self._sinks = sinks

    def run(self, extractor: Extractor) -> list[str]:
        items = extractor.extract(self._source.lines())
        summary = extractor.summary(items)
        for sink in self._sinks:
            sink.write(summary, items)
        return items


def run_task(extractor: Extractor, folder: Path | None = None) -> list[str]:
    folder = folder or Path(__file__).parent
    runner = TaskRunner(
        source=TextFileSource(folder / "mailbox.txt"),
        sinks=[ConsoleSink(), TextFileSink(folder / "output.txt")],
    )
    return runner.run(extractor)
