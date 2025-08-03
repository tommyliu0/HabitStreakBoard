from __future__ import annotations

from pathlib import Path
from datetime import date

from hbst.store import Store
from hbst.cli import streak
from hbst.metrics import completion_rate


TEMPLATE = """
<!doctype html>
<meta charset="utf-8"/>
<title>Habit Streak Board</title>
<style>
body{font-family:system-ui,-apple-system,Segoe UI,Roboto,Ubuntu,Helvetica,Arial,sans-serif;padding:24px;}
table{border-collapse:collapse;width:100%;}
th,td{border:1px solid #ddd;padding:8px;}
th{background:#f8f8f8;text-align:left}
.ok{color:#2e7d32;font-weight:600}
.miss{color:#b71c1c}
</style>
<h1>Habit Streak Board</h1>
<p>As of {today}</p>
<table>
 <tr><th>Habit</th><th>Current</th><th>Longest</th><th>Days</th><th>Rate</th></tr>
 {rows}
</table>
"""


def render_row(name: str, cur: int, lon: int, days: int, rate: float) -> str:
    cls = "ok" if cur else "miss"
    return f"<tr><td>{name}</td><td class='{cls}'>{cur}</td><td>{lon}</td><td>{days}</td><td>{rate}%</td></tr>"


def main(data_path: str, out_path: str) -> None:
    s = Store(Path(data_path))
    rows = []
    for h in s.list():
        cur, lon = streak(h.logs)
        rate = completion_rate(h.logs)
        rows.append(render_row(h.name, cur, lon, len(h.logs), rate))
    html = TEMPLATE.format(today=date.today().isoformat(), rows="\n ".join(rows))
    Path(out_path).write_text(html, encoding="utf-8")


if __name__ == "__main__":  # pragma: no cover
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("-d", "--data", required=True)
    ap.add_argument("-o", "--out", required=True)
    args = ap.parse_args()
    main(args.data, args.out)
