#!/usr/bin/env python3
"""Write the final one-sentence entry to /output/entry.txt."""

import os

ENTRY = (
    "If Wi-Fi dies, my backup plan is a porch-flashlight group chat: "
    "two blinks for yes, three for no, and one long glare for "
    "'per my last blink'."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
