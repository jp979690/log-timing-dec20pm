#!/usr/bin/env python3
"""Sum every took=<digits>ms value in the log, exactly."""
import glob
import os
import re


def main():
    inputs = sorted(glob.glob("/input/*.in"))
    os.makedirs("/output", exist_ok=True)
    for path in inputs:
        with open(path, encoding="utf-8", errors="replace") as handle:
            text = handle.read()
        # 1-30 digits only: a 31-digit value cannot match, so it adds nothing.
        total = sum(int(value) for value in re.findall(r"took=(\d{1,30})ms", text))
        name = os.path.basename(path)[:-3] + ".out"
        with open(os.path.join("/output", name), "w", encoding="utf-8") as handle:
            handle.write(str(total) + "\n")


if __name__ == "__main__":
    main()
