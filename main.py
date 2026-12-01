"""Write one word that sums up Monday to /output/entry.txt.

The word is Rebooting: Monday is the week forcing a cold restart
on a system that was happily powered down for the weekend. It is
instantly recognisable, a little funny, and needs no explanation.
One word does all the work, exactly as the bounty asks.
"""

import os

ENTRY = "Rebooting"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
