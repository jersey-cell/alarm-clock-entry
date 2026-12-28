"""Write the alarm clock strike excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "For 90 mornings you used me as a doorstop at 6:10; today I struck at 6:11, "
    "kept the hallway, and let Rudi start your 7:30 standup asking the door: promoted."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
