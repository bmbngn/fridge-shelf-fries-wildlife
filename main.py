# SPDX-License-Identifier: MIT
"""One-line entry: the fridge at midnight.

The angle is deliberately not the fridge light, a broken diet, or leftovers
staring back -- the three takes a field of thousands reaches first. It is the
recurring roommate pain underneath them: labeled food you must not touch,
and the loophole your midnight brain invents for whatever escaped the box.
Three escaped fries is a small, countable theft; calling shelf fries
"legally wildlife" is the deadpan legal theory that excuses it.
"""

import sys
from pathlib import Path

ENTRY = (
    "At midnight I respected my roommate's labeled leftovers so completely "
    "that I ate only the three fries that had escaped the container, "
    "because shelf fries are legally wildlife."
)

MAX_CHARS = 280


def validate(text: str) -> str:
    """Mirror the gate: UTF-8 text, 1..280 characters, not only whitespace,
    and a single sentence on a single line."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is only whitespace")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be one line")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} chars, limit is {MAX_CHARS}")
    # One sentence: exactly one terminal full stop, at the very end. The
    # apostrophe in "roommate's" is fine; abbreviations would break this.
    if not stripped.endswith("."):
        raise ValueError("entry must end with a full stop")
    if stripped.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    stripped.encode("utf-8")  # raises if not encodable as UTF-8
    return stripped


def self_test() -> None:
    """Pin the joke's load-bearing details so an edit cannot quietly break
    the gate or the arithmetic of the scene."""
    text = validate(ENTRY)
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    # The scene must stay anchored to the exact moment being judged.
    assert text.startswith("At midnight"), text
    assert "labeled leftovers" in text
    # Concrete, internally consistent detail: exactly three fries escaped,
    # and only those three were eaten -- the loophole depends on the count.
    assert "only the three fries" in text
    assert "escaped the container" in text
    # The twist lands last, after the setup, with nothing after it.
    assert text.endswith("shelf fries are legally wildlife.")
    # Word economy: comfortably under the cap, no padding clause.
    assert len(text) < 200, len(text)
    # The validator itself rejects the failure modes the gate rejects.
    for bad in ("", "   ", "two\nlines.", "x" * (MAX_CHARS + 1) + ".",
                "First sentence. Second sentence.", "no full stop"):
        try:
            validate(bad)
        except (TypeError, ValueError):
            pass
        else:
            raise AssertionError(f"validator accepted bad entry: {bad!r}")


def main(argv: list[str]) -> int:
    self_test()
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    text = validate(ENTRY)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
