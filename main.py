"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line (117 characters,
within the 120-character gate) to /output/entry.txt.
"""
from pathlib import Path

LINE = "Out of office, out of signal, out of excuses \u2014 back Monday, rested, sunburnt, and ready to pretend I read everything."

if __name__ == "__main__":
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
