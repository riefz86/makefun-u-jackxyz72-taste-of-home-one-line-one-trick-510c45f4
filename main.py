"""One home recipe line: a dish and the trick that makes it taste like home."""

import os

TEXT = (
    "Mom's chicken soup: simmer lid-cracked with one bay leaf, add noodles "
    "last so they drink the golden broth instead of drowning — tastes like "
    "being called in from the rain, middle name included."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
