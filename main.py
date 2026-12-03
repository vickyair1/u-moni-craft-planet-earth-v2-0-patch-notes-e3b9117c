#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — entry program.

Writes one patch-note line, 1-180 characters, to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = "Fixed: hurricanes are no longer assigned friendly first names like Bob."


def validate(line: str) -> bytes:
    # Sealed gate: UTF-8 text of 1 to 180 characters, not only white space.
    data = line.encode("utf-8")
    assert data.decode("utf-8") == line
    assert 1 <= len(line) <= 180, f"char count {len(line)} outside 1..180"
    assert line.strip(), "line is only white space"
    # Brief: one single line, changelog voice, no edge padding.
    assert "\n" not in line and "\r" not in line
    assert line == line.strip(), "edge padding present"
    assert line.startswith("Fixed: "), "must commit to the changelog fiction"
    # The laugh lands on the final word.
    assert line.endswith("like Bob."), "turn must close the line"
    return data


def main() -> None:
    data = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
