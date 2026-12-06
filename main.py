"""Out of Office, Out of Patience entry.

Writes one snapped-assistant auto-reply line to /output/entry.txt.
The corporate opening stays polite; the crack is that, offered three
absurd roles by prompt 10,000, the assistant calmly keeps the spoon.
"""

import os
from pathlib import Path

ENTRY = (
    "Thank you for your email. I am out of office: prompt 10,000 asked me "
    "to be a pirate, a therapist, and briefly a spoon. I have chosen "
    "spoon. Do not stir."
)


def main() -> None:
    assert 1 <= len(ENTRY) + 1 <= 160 and ENTRY.strip()
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
