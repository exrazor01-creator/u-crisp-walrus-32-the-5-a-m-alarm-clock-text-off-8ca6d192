#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off: one short funny text from an alarm
clock, ending with a period.

Gate: /output/entry.txt, UTF-8, 1-140 characters, not only whitespace.
Snooze-button material is what the judge is tired of, so the clock talks
like a debt collector: every snooze is a loan, and it collects interest.
"""
import os

TEXT = (
    "It's 5 A.M. I don't make the rules, I just scream them -- "
    "snooze is a loan, and I'm the interest."
)
LIMIT = 140


def validate(text):
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, gate is {LIMIT}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("the text must end with a period")


def main():
    validate(TEXT)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    with open(out, encoding="utf-8") as fh:
        if fh.read() != TEXT:
            raise RuntimeError("read-back mismatch")
    print(f"{len(TEXT)} chars: {TEXT}")


if __name__ == "__main__":
    main()
