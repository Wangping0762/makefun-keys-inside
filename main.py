"""Write the keys' one-sentence excuse."""

import os
from pathlib import Path

ENTRY = (
    "We locked ourselves in for one night off from your pocket's loose "
    "change, lint and midnight lock-jabbing, and frankly the doormat "
    "looked like it needed company."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
