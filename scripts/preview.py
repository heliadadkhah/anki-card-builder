#!/usr/bin/env python3
"""
Open Anki card preview HTML files in the browser.

During setup, Claude generates preview HTML files directly and passes their
paths here to open them. This script is a thin launcher — HTML generation
happens in Claude based on docs/design/CARD_PRESETS.md and
docs/design/card-template.md.

Usage:
  python3 scripts/preview.py <file1.html> [file2.html] [file3.html]

Example (from setup phase):
  python3 scripts/preview.py \\
    .claude-design/card-previews/preview-a.html \\
    .claude-design/card-previews/preview-b.html \\
    .claude-design/card-previews/preview-c.html
"""
import os, subprocess, sys

LABELS = "ABCDEFGHIJ"

def main():
    paths = sys.argv[1:]

    if not paths:
        print(__doc__)
        sys.exit(0)

    print(f"\nOpening {len(paths)} preview(s):\n")
    for i, path in enumerate(paths):
        label = LABELS[i] if i < len(LABELS) else str(i + 1)
        abs_path = os.path.abspath(path)

        if not os.path.exists(abs_path):
            print(f"  {label} — NOT FOUND: {path}")
            continue

        subprocess.Popen(["open", abs_path])
        print(f"  {label} — {path}")

    print()

if __name__ == "__main__":
    main()
