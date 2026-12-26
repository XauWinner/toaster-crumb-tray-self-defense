"""Deterministic entry program for the make.fun toaster one-liner bounty.

Writes exactly one humorous excuse line, as UTF-8 bytes with no trailing
newline, to /output/entry.txt. The line is fixed: running this program any
number of times always produces byte-identical output.
"""

from pathlib import Path

LINE = (
    "I burnt it on purpose. After 47 mornings of you forgetting "
    "to empty my crumb tray, this was self-defense."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def validate_line(line: str) -> str:
    """Validate ``line`` against the full bounty gate, returning it unchanged.

    Gate rules, each enforced with its own specific ValueError:
    - the value must be a str;
    - it must not contain a newline or carriage return (single line);
    - it must be non-empty;
    - it must be at most MAX_CHARS (160) characters long;
    - it must not be whitespace-only;
    - it must be encodable as UTF-8.
    """
    if not isinstance(line, str):
        raise ValueError(
            f"entry must be a str, got {type(line).__name__}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError(
            "entry must be a single line: newline/carriage-return not allowed"
        )
    if len(line) == 0:
        raise ValueError("entry must be non-empty: got 0 characters")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry exceeds gate cap: {len(line)} characters > {MAX_CHARS}"
        )
    if line.strip() == "":
        raise ValueError("entry must not be whitespace-only")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not UTF-8 encodable: {exc}") from exc
    return line


def write_entry(line: str = LINE, output_path: Path = OUTPUT_PATH) -> Path:
    """Write ``line`` to ``output_path`` as UTF-8 bytes, no trailing newline.

    The line is validated against the gate before anything is written.
    Parent directories are created if needed. Returns the path written.
    """
    validate_line(line)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(line.encode("utf-8"))
    return output_path


def main() -> None:
    """Entry point: write the fixed one-liner to the gate output path."""
    write_entry()


if __name__ == "__main__":
    main()
