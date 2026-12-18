"""Write the self-incriminating bug-report subject line to /output/entry.txt.

The reporter is plainly at fault: three self-blocks for messaging
himself at 2am, then a spam report against himself, leaving search
with 0 results for his own name.
"""

import os

LINE = (
    "BUG: Search finds 0 results for my own name since I blocked myself "
    "3 times for messaging myself at 2am, then reported me for spam"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
