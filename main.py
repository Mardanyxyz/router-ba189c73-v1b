"""Router excuse entry.

The router does not apologise or blame the connection: at 99% it claims
it inspected the download, judged the owner's folder names, and chose
to intervene. The sting is saved for the final two words.
"""

import os

LINE = (
    "At 99%, your download asked what the file was for. "
    "I have seen your folder names. I intervened."
)

MAX_CHARS = 180


def output_path() -> str:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def validate(line: str) -> str:
    """Fail loudly rather than write a line the gate would reject."""
    if not 1 <= len(line) <= MAX_CHARS or not line.strip():
        raise ValueError(f"excuse is {len(line)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in line:
        raise ValueError("excuse must be a single line")
    return line


def main() -> None:
    line = validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
