#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single funny doomsday-prediction line to /output/entry.txt.
Standard library only.
"""

import os

LINE = "January 19, 2038: the world ends at 03:14:07 UTC when every computer clock rolls over and sends us all back to 1901."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
