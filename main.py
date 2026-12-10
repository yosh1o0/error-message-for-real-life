"""Real-life error message entry.

The program materialises one joke error message as a text file in
the output directory chosen through the environment.
"""

import os

MESSAGE_PARTS = [
    "ERROR 418-SNOOZE: You set five alarms for 6:00 a.m. and negotiated",
    "with all of them; departure is now mathematically impossible.",
]

OUTPUT_NAME = "entry.txt"


def compose_message() -> str:
    """Join the fragments into the single finished line."""
    return " ".join(MESSAGE_PARTS)


def write_entry() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUTPUT_NAME)
    with open(target, "w", encoding="utf-8") as handle:
        # One line, terminated by a single newline.
        handle.write(compose_message())
        handle.write("\n")


if __name__ == "__main__":
    write_entry()
