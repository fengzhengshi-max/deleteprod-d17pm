"""Leave one very polite note after a very large mistake.

The entry is a single line written to /output/entry.txt, as the
competition requires.  Locally, if /output is not writable, the
same line is written to ./output/entry.txt so it can be inspected.
"""

import os

LINE = (
    "Dear team, thank you for trusting me with the keys; I'm mortified "
    "to say I've deleted production, entirely my fault — please forgive "
    "me, and let me stay, make tea, and help rebuild it row by row."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()
