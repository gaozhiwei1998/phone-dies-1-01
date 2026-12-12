"""Entry for make.fun competition u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.

Writes one phone-at-1% joke line to /output/entry.txt (gate: 160 characters).
"""
import os

LINE = "At 1% my phone becomes honest: it shows me the charger, the exit, and every bad decision that led us here, then dies mid-sentence."


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if len(text) > 160:
        raise ValueError("entry line is over the 160-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
