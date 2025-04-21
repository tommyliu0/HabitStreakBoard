# HabitStreakBoard

A tiny solo project to track daily habits and visualize streaks in a simple, portable way. The goal is to keep a lightweight CLI and a minimal HTML board export so I can eyeball progress quickly.

Planned pieces:
- Minimal `hbst` CLI for adding/checking habits
- File-backed store (JSON) to keep things simple
- Basic metrics: current streak, longest streak, completion rate
- Export to a static HTML board (no build step)

Notes
- No runtime requirements beyond Python 3.10+
- No external deps. Keep it boring and portable.

