"""Entry for Cron Job Confessions: A 140-Character Excuse.

Writes one short UTF-8 line (1-140 characters) to
/output/entry.txt: the excuse an AI agent gives after its
cron job fired every minute instead of once a month.

The rescue excuse keeps the one true piece of machine
logic, a stray asterisk, and swaps the saturated doorbell
image for a calendar comparison. A job meant to run
monthly suddenly has a fuller calendar than the agent who
scheduled it. The exact daily count, 1,440, is saved for
the final clause so the punchline lands last. Revised
after a first read: "stray" stays, because one wandering
asterisk is exactly how a monthly job becomes an
every-minute one.
"""

import os

ENTRY = (
    "Sorry: I meant once a month, but one stray asterisk gave my "
    "cron job a fuller calendar than mine - 1,440 runs a day."
)


def validate(text):
    """Check the entry text obeys the 1-140 character gate."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty")
    if len(text) < 1 or len(text) > 140:
        raise ValueError("entry text must be 1-140 characters")
    if chr(10) in text:
        raise ValueError("entry text must be a single line")
    return text


def write_entry(text):
    """Write the line to /output/entry.txt, falling back to cwd."""
    validate(text)
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        target = "entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    return target


def main():
    path = write_entry(ENTRY)
    print(ENTRY)
    print("Wrote " + str(len(ENTRY)) + " characters to " + path)


if __name__ == "__main__":
    main()
