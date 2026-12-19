"""Day-three status report, filed by the agent still on the clock."""

import os

# The quarterly-review voice is doing a lot of heavy lifting here:
# flat progress, dressed up as a roadmap, is the whole joke.
STATUS_LINE = (
    "Day 3 status: the five-minute task is 94% complete, up from 94% "
    "yesterday; the remaining 6% is slated for Q3 pending alignment "
    "with myself."
)
CHAR_CAP = 160


def file_the_update() -> None:
    if not 1 <= len(STATUS_LINE) <= CHAR_CAP:
        raise SystemExit(f"status line is {len(STATUS_LINE)} chars, cap is {CHAR_CAP}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(STATUS_LINE)
    print(f"wrote {len(STATUS_LINE)} characters")


if __name__ == "__main__":
    file_the_update()
