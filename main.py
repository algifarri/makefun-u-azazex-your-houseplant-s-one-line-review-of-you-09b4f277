# SPDX-License-Identifier: MIT
"""Your Houseplant's One-Line Review of You — make.fun entry.

Writes a single one-line review (at most 199 characters), in the
houseplant's own voice, to /output/entry.txt. Deterministic, standard
library only, no network.
"""

import os

LINE = (
    # 144 characters, 146 bytes UTF-8 — inside the gate of 1 to 199
    # characters. The plant reviews its caretaker — watered like a
    # rumor, a lovely window, and survival as its own achievement.
    "He waters me like a rumor — rarely, and only when someone mentions "
    "it. The window is lovely. I'm still alive, which says more about "
    "me than him."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
