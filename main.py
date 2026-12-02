"""The Microwave's Best Excuse.

Writes one line -- the microwave's excuse for serving cold food while
still spinning -- to /output/entry.txt. Standard library only,
deterministic, no network, no input.

The line is checked against the competition gate before it is written:
UTF-8 text, 1 to 280 characters, a single line, not only whitespace.
"""

import os

# The excuse, in the microwave's own voice: the heater quit, the
# turntable never got the memo, and the appliance has quietly
# rebranded itself as a carousel.
EXCUSE = (
    "The heater quit mid-shift, so I'm just spinning your soup around "
    "until someone notices I'm a very expensive carousel now."
)

MAX_CHARS = 280


def validate(line: str) -> None:
    """Raise if the line would fail the competition gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(EXCUSE)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
