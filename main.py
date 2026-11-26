"""One line, no deadline met.

Entry for the make.fun bounty
u-markk-st-one-line-no-deadline-met-6adc00ce.

The excuse: "I was going to meet the deadline, but then I met
a documentary about octopuses and we had a connection." One
sentence, 103 characters. The joke turns on the last words: the
deadline was not missed through laziness or disaster, but
because a nature documentary proved more compelling than the
work — and the speaker says it with the straight face of
someone reporting a genuine romantic encounter. It sounds like
something a person would actually say when cornered, just
exaggerated enough, and the angle is fresh: no dog ate the
homework, no traffic jam, no alarm that failed to ring.

The program writes the single excuse to /output/entry.txt.
"""

import os

ENTRY = (
    "I was going to meet the deadline, but then I met a "
    "documentary about octopuses and we had a connection."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
