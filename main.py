"""One-line entry: the error message real life should actually show.

The joke: a deadpan, realistic error code (418-SNOOZE) attached to
the most everyday failure there is — snoozing through five alarms
and then doing the maths. One sentence, 20 words. Gate check: the
line is 128 characters, inside the kit's 1-to-180 character gate
(and its 25-word brief), written plus one trailing newline to
ENTRY_OUTPUT_DIR/entry.txt (default /output/entry.txt). No input,
no network, deterministic."""

from os import environ
from pathlib import Path

LINE = 'ERROR 418-SNOOZE: You set five alarms for 6:00 a.m. and negotiated with all of them; departure is now mathematically impossible.'


def write_entry() -> Path:
    """Write LINE plus exactly one trailing newline; return the path."""
    out_dir = Path(environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
