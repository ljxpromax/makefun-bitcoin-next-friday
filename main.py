"""Write the Bitcoin next-Friday call for the make.fun bounty."""

import os


PARTS = [
    "$46,200 next Friday — spot ETF outflows ",
    "keep bleeding while leveraged longs ",
    "refuse to capitulate, so every bounce ",
    "gets sold into.",
]


def build_line() -> str:
    """Assemble the single price call from its number and reason."""
    return "".join(PARTS)


def validate_line(line: str) -> str:
    """Keep the gate happy: one non-empty line, at most 160 characters."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > 160:
        raise ValueError(f"entry line is {len(line)} characters, over the 160 limit")
    if not line.startswith("$") or "next Friday" not in line:
        raise ValueError("entry line must open with a dollar price for next Friday")
    return line


def main() -> None:
    line = validate_line(build_line())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
