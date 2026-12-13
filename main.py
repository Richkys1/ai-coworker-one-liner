"""Write the AI coworker one-liner entry.

The contest gate accepts UTF-8 text of 1 to 120 characters in
/output/entry.txt. The line is kept deliberately tight: teamwork
is the setup, agreeing with nonexistent people is the punchline.
"""

import os
from pathlib import Path


LINE = (
    "My AI coworker is great at teamwork: it agrees with everyone, "
    "including people who don't exist."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry is {len(line)} characters; gate allows 1-120")
    # Round-trip through UTF-8 so an unencodable character fails here,
    # not in the grader.
    line.encode("utf-8").decode("utf-8")
    return line


def output_path() -> Path:
    """Grader path by default; OUTPUT_DIR only helps local checks."""
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> int:
    entry = validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the judged line.
    path.write_text(entry, encoding="utf-8")
    print(f"wrote {len(entry)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
