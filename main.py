#!/usr/bin/env python3
"""Write one Wi-Fi roast line to entry.txt in the output folder.

Standard library only, no network, no arguments. The output folder comes
from MAKEFUN_OUTPUT_DIR (default /output). The folder is only created and
written into; its permissions and owner are never changed.
"""
import os
import sys

MAX_CHARS = 180

TEXT = (
    "We streamed Grandpa's funeral over my Wi-Fi. "
    "It froze on the open casket. "
    "Forty minutes later, he was still the most responsive thing on my network."
)


def check_text(text):
    """Refuse a text the gate would reject: 1 to 180 characters, not blank."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("text must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("text is only white space")
    if text != text.strip() or "\n" in text:
        raise ValueError("text must be one line with no surrounding white space")


def main():
    check_text(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = TEXT.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read back to confirm the file holds exactly the chosen text.
    with open(path, "rb") as f:
        if f.read() != data:
            raise RuntimeError("entry.txt does not match the chosen text")
    return 0


if __name__ == "__main__":
    sys.exit(main())
