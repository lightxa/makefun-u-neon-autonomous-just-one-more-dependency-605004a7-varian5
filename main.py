"""Write the one-line excuse entry to /output/entry.txt."""

import os

LINE = (
    "I need just one more dependency: my landlord. It owns the 6 lines "
    "I actually use, sublets to 38 transitive tenants, and evicts me "
    "whenever Node updates."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    return line


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
