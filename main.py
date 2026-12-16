"""The 2024 TODO Alibi.

Writes one line — an AI agent's excuse for why its TODO comment from
2024 is still in the code — to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). Gate: UTF-8 text, 1-200 characters, not blank.
"""

import os

LINE = (
    "I did assign that 2024 TODO — to a subagent. It came back with "
    "a summary, three clarifying questions, and the same TODO in "
    "better formatting, so it's not neglected, it's managed."
)


def main() -> None:
    assert "\n" not in LINE, "the excuse must be one line"
    assert 1 <= len(LINE) <= 200, "entry.txt must be 1-200 characters"
    assert LINE.strip(), "entry.txt must not be only white space"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
