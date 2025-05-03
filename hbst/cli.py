from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

from .store import Store
from .metrics import completion_rate


def streak(logs: list[str]) -> tuple[int, int]:
    if not logs:
        return 0, 0
    days = sorted(date.fromisoformat(d) for d in logs)
    longest = 1
    current = 1 if days[-1] == date.today() else 0
    run = 1
    for i in range(1, len(days)):
        if (days[i] - days[i - 1]).days == 1:
            run += 1
        elif days[i] != days[i - 1]:
            longest = max(longest, run)
            run = 1
    longest = max(longest, run)
    return current, longest


def cmd_list(store: Store) -> int:
    for h in store.list():
        cur, lon = streak(h.logs)
        rate = completion_rate(h.logs)
        print(f"- {h.name} (cur {cur}, max {lon}, days {len(h.logs)}, {rate}% )")
    return 0


def cmd_add(store: Store, name: str) -> int:
    store.add(name)
    print(f"created: {name}")
    return 0


def cmd_log(store: Store, name: str, when: str | None) -> int:
    d = date.fromisoformat(when) if when else date.today()
    store.log(name, d)
    print(f"logged {name} @ {d.isoformat()}")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="hbst", description="Habit Streak Board CLI")
    p.add_argument("-d", "--data", default=str(Path.home() / ".hbst" / "store.json"))
    sub = p.add_subparsers(dest="cmd", required=True)

    s_list = sub.add_parser("ls", help="list habits")

    s_add = sub.add_parser("add", help="add habit")
    s_add.add_argument("name")

    s_log = sub.add_parser("log", help="log completion")
    s_log.add_argument("name")
    s_log.add_argument("--date", dest="when", help="YYYY-MM-DD")

    args = p.parse_args(argv)
    store = Store(Path(args.data))

    if args.cmd == "ls":
        return cmd_list(store)
    if args.cmd == "add":
        return cmd_add(store, args.name)
    if args.cmd == "log":
        return cmd_log(store, args.name, args.when)
    return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
