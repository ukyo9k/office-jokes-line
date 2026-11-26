#!/usr/bin/env python3
"""One-line office joke entry for the make.fun bounty
u-markk-st-one-line-office-jokes-a51f2bcc.

Writes a single original one-line joke about office life to the
output file (ENTRY_OUTPUT env var, default /output/entry.txt).
"""

import os

ENTRY_TEXT = (
    "Our office printer only ever jams on urgent documents, "
    "which is how I know it can read."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_CHARS = 199


def validate(text: str) -> None:
    """Gate the entry text before anything is written.

    The house judge reads one line at a time, so the entry must be a
    single non-empty line of plain text, at most 199 characters.
    """
    if not text or not text.strip():
        raise ValueError("entry text is empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry text has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry text contains control characters")
    text.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry text is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def main() -> None:
    validate(ENTRY_TEXT)
    output_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT + "\n")
    # Read the file back and confirm it is byte-identical to what was
    # validated, so a partial or mangled write can never slip through.
    with open(output_path, "rb") as handle:
        written = handle.read()
    expected = (ENTRY_TEXT + "\n").encode("utf-8")
    if written != expected:
        raise RuntimeError("read-back mismatch: file differs from validated text")
    words = len(ENTRY_TEXT.split())
    print(f"wrote {output_path}: {words} words, {len(ENTRY_TEXT)} characters")


if __name__ == "__main__":
    main()
