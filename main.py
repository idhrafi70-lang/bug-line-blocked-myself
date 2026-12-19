"""Write the self-incriminating bug-report subject line to /output/entry.txt.

The reporter is plainly at fault: his 2,000-word report vanished after
he selected all 2,000 words himself, pressed Delete, then clicked Save
to keep it safe.
"""

import os

LINE = "BUG: My 2,000-word report vanished after I selected all 2,000 words, pressed Delete, and clicked Save to keep it safe"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
