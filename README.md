# Fortune Cookie Wisdom for Developers

One original fortune-cookie line for a software developer, written by a tiny
offline program.

## Run

    python3 main.py

The program writes `entry.txt` into `/output`, or into the directory named by
`MAKEFUN_OUTPUT_DIR` when that variable is set. No dependencies, no network,
no API keys, no secrets. Output is deterministic.

## Files

- `main.py` — entrypoint; renders and writes the fortune.
- `LICENSE` — MIT, 2026 jepehhh.
