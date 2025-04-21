from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from datetime import date
from pathlib import Path
from typing import Dict, List


@dataclass
class Habit:
    name: str
    created: str
    logs: List[str]


class Store:
    def __init__(self, path: Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self._write({"habits": []})

    def _read(self) -> Dict:
        with self.path.open("r", encoding="utf-8") as f:
            return json.load(f)

    def _write(self, data: Dict) -> None:
        tmp = self.path.with_suffix(".tmp")
        with tmp.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        tmp.replace(self.path)

    def list(self) -> List[Habit]:
        raw = self._read()
        return [Habit(**h) for h in raw.get("habits", [])]

    def get(self, name: str) -> Habit | None:
        for h in self.list():
            if h.name == name:
                return h
        return None

    def add(self, name: str) -> Habit:
        if self.get(name):
            raise ValueError("habit exists")
        habits = self.list()
        h = Habit(name=name, created=date.today().isoformat(), logs=[])
        habits.append(h)
        self._write({"habits": [asdict(x) for x in habits]})
        return h

    def log(self, name: str, when: date | None = None) -> Habit:
        when = when or date.today()
        habits = self.list()
        found = False
        for i, h in enumerate(habits):
            if h.name == name:
                if when.isoformat() not in h.logs:
                    h.logs.append(when.isoformat())
                    h.logs.sort()
                habits[i] = h
                found = True
                break
        if not found:
            raise ValueError("habit not found")
        self._write({"habits": [asdict(x) for x in habits]})
        return h

