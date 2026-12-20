"""Write the one-line sick-day excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry boss, can't come in: I sneezed so hard my soul left my body, "
    "saw my inbox, and is refusing to re-enter until Monday."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
