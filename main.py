#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes one <=280-char repeatable AI Shorts formula to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""
import os

ENTRY = (
    "HOOK 0-2s: 06:00 alarm+'My AI farmed all night—paid?' "
    "Loop:balance? CAPS: word-by-word bold, yellow $/time, low. "
    "MAP: 02:00 claimed, 03:30 swapped, 05:00 staked, 1 fail; "
    "rehook 8s/20s; end balance+Q 'tomorrow?' "
    "TOOLS: CapCut captions 9:16 30fps VO1.5x. NEXT: same locks, new loop"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be whitespace only"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
