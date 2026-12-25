import os
from pathlib import Path

ENTRY = (
    "You haven't emptied my crumb tray since Thanksgiving, then forced a "
    "bagel in sideways on 6 — that charcoal wasn't breakfast, it was my "
    "resignation letter."
)
LIMIT = 160


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"{len(ENTRY)} chars over limit {LIMIT}"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
