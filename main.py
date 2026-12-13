"""Write one excuse for a 400-line config file that prints hello world.

The line is a fixed, deterministic string. It is written to
/output/entry.txt, the path the competition harness reads, creating
the directory first so the program does not depend on the current
working directory.
"""

from pathlib import Path

LINE = (
    "I added 400 lines of config so 'hello world' could fail twelve "
    "configurable ways, with a rollback plan, instead of one honest one."
)


def check(line: str) -> str:
    """Fail loudly rather than emit anything but one line."""
    if not line.strip() or "\n" in line:
        raise ValueError("entry must be a single non-empty line")
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
