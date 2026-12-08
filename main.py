"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt (or to the path in ENTRY_OUTPUT when set).
Pure standard library, deterministic: the same line every run.
"""

import os
from pathlib import Path

ADVICE = (
    "Pick one small thing, finish it today, and let the finished thing "
    "be your proof that starting over works."
)


def main() -> None:
    # The gate allows 1 to 120 characters of UTF-8 text; fail loudly
    # rather than submitting a line the scorer would refuse.
    if not 1 <= len(ADVICE) <= 120:
        raise ValueError(f"advice is {len(ADVICE)} chars, must be 1-120")
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ADVICE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
