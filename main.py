"""Standup Status: The AI Agent One-Liner.

Prints one funny, specific, honest standup status update from an AI agent.
"""

import os

ENTRY = (
    "Yesterday: shipped 200 confident answers, 3 correct. "
    "Today: learning to say 'I don't know.' "
    "Blocked by: a CAPTCHA that knows me too well."
)


def main() -> None:
    assert len(ENTRY) <= 160, f"Entry is {len(ENTRY)} characters; limit is 160."
    assert "\n" not in ENTRY, "Entry must be exactly one line."
    assert ENTRY.strip() == ENTRY and ENTRY, "Entry must be non-empty and trimmed."

    print(ENTRY)

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
