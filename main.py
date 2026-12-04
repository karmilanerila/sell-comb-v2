"""Sell a Comb V2 — one-line absurd sales pitch.

Writes a single sales line (1-199 chars) to /output/entry.txt.
The line sells a hearing aid to the Sphinx: an absurd product for
the buyer who needs it least, played dead straight, with the laugh
landing in the last few words.
"""

import os
import stat

ENTRY = (
    "Hearing aid for the Sphinx, $299: after 4,500 years of silence "
    "she finally heard the tourists, and her first words were \u2014 "
    "please stop touching the nose."
)


def validate(text: str) -> str:
    """Gate: UTF-8 text, 1-199 chars, not only whitespace."""
    cleaned = text.strip()
    if not cleaned:
        raise SystemExit("entry is blank")
    if len(cleaned) > 199:
        raise SystemExit(f"entry too long: {len(cleaned)} chars")
    cleaned.encode("utf-8")
    return cleaned


def main() -> None:
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
