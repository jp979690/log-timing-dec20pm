#!/usr/bin/env python3
"""Sum every took=<digits>ms timing in the log, exactly.

Only 1 to 30 digits count: the pattern cannot match a 31-digit value,
a signed value, a decimal, or any unit other than the lowercase ms,
which is exactly the reading the brief's examples use.
"""
import re
from pathlib import Path

TIMING = re.compile(r"took=(\d{1,30})ms")


def total_ms(log_text: str) -> int:
    """Add up every counted timing; Python ints keep 30-digit sums exact.

    Leading zeros change nothing, and a line with no counted timing
    simply contributes zero to the sum.
    """
    return sum(int(digits) for digits in TIMING.findall(log_text))


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    for input_path in sorted(Path("/input").glob("*.in")):
        log_text = input_path.read_text(encoding="utf-8", errors="replace")
        answer = str(total_ms(log_text)) + "\n"
        (output_dir / (input_path.stem + ".out")).write_text(
            answer, encoding="utf-8"
        )


if __name__ == "__main__":
    main()
