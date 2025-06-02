# HabitStreakBoard

A tiny solo project to track daily habits and visualize streaks in a simple, portable way. The goal is to keep a lightweight CLI and a minimal HTML board export so I can eyeball progress quickly.

Planned pieces:
- Minimal `hbst` CLI for adding/checking habits
- File-backed store (JSON) to keep things simple
- Basic metrics: current streak, longest streak, completion rate
- Export to a static HTML board (no build step)

Quickstart
- `python -m hbst.cli add reading`
- `python -m hbst.cli log reading --date 2025-05-01`
- `python -m hbst.cli ls`
- `python scripts/export_board.py -d ~/.hbst/store.json -o board.html`

Notes
- No runtime requirements beyond Python 3.10+
- No external deps. Keep it boring and portable.
