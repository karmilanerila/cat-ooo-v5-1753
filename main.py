#!/usr/bin/env python3
"""Cat's Out-of-Office: writes the cat's one-line auto-reply.

The cat has been impersonating its vacationing owner by text to the
neighbor, securing a daily 6:20 dinner in a blue bowl. The auto-reply
confesses the scheme and lands on the owner's uselessness by contrast:
she brings dinner, he brings nothing until Thursday. One line, 170 chars.
"""
import os

LINE = (
    "Auto-reply: my owner is on vacation, but I've been texting "
    "Mrs. Patel as him: 'the cat is starving, 6:20, blue bowl.' "
    "She brings dinner. He brings nothing until Thursday."
)


def check(line: str) -> str:
    """Validate the gate: one UTF-8 line of 1-200 characters."""
    assert 1 <= len(line) <= 200, len(line)
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    return line


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
