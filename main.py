"""Write the umbrella's one-line excuse to entry.txt (1-280 chars).

The excuse: the umbrella left because it is only remembered when
it rains, and went looking for someone who misses it on sunny days.
"""

import os
from pathlib import Path

ENTRY = (
    "I didn't vanish — you only remember me when it rains, "
    "so I left to find someone who'd miss me on sunny days too."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
