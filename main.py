#!/usr/bin/env python3
"""Write one sentence of advice for someone starting over.

Pure Python stdlib. Writes the line to /output/entry.txt, falling back
to ./output/entry.txt when /output is not writable (local testing).
"""

import os

LINE = "Today, don't rebuild your life; just make tea, clear one surface, and answer one kind text."


def output_path():
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write_probe"
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    # Runtime gate check: 1-120 characters, not only whitespace.
    assert 1 <= len(LINE) <= 120, f"line length {len(LINE)} outside 1-120"
    assert LINE.strip(), "line must not be only whitespace"
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Read-back verification: the file must contain exactly our line.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n", "entry.txt does not match the intended line"
    assert 1 <= len(written.strip()) <= 120
    print(LINE)


if __name__ == "__main__":
    main()
