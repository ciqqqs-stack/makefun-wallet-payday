#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one line (<=200 characters) to /output/entry.txt: the honest
thing a wallet would say the day after payday, in its own voice.
"""

import os

LINE = (
    "Yesterday I was $2,847 and you called me healthy. "
    "Today I'm $11.42 and a CVS receipt — rent took $1,400, "
    "your ex's 'closure' dinner took $186, and 1 a.m. you "
    "Venmo'd $63 for 'pizza??'"
)


def main() -> None:
    assert len(LINE) <= 200, f"line too long: {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
