"""Standup Alibi Sprint entry that validates and writes a one-line excuse to /output/entry.txt."""

from pathlib import Path
import tempfile
import unicodedata

ALIBI = (
    "Sorry I missed standup — my smartwatch detected a fall, "
    "called my emergency contact, and I have spent the morning "
    "convincing my mother I am not dead."
)


def format_alibi(text: str = ALIBI) -> str:
    """Validate and return the single-line standup alibi without surrounding whitespace."""
    line = text.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("Alibi must be a single line")
    if not (1 <= len(line) <= 180):
        raise ValueError(f"Alibi length must be 1..180 chars, got {len(line)}")
    if any(unicodedata.category(ch).startswith("C") for ch in line):
        raise ValueError("Alibi must not contain control characters")
    if not any(ch.isalnum() for ch in line):
        raise ValueError("Alibi must contain at least one alphanumeric character")
    return line


def write_entry(target: Path = Path("/output/entry.txt")) -> Path:
    """Write the alibi entry to target, falling back to a temp directory on OSError."""
    payload = f"{format_alibi()}\n"
    try:
        with open(target, "w", encoding="utf-8", newline="\n") as f:
            f.write(payload)
        return target
    except OSError:
        fallback_path = Path(tempfile.mkdtemp(prefix="standup-alibi-")) / "entry.txt"
        with open(fallback_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(payload)
        return fallback_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
