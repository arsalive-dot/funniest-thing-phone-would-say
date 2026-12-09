"""The funniest thing a phone would say, if it could talk.

Writes one line, in the phone's own voice, to /output/entry.txt.
The line is 178 characters, inside the bounty gate of 1-200 characters.
"""

import os

LINE = "I've watched you type \"I'm on my way\" from your couch seventeen times this week while eating chips, and each time I had to lie to your friends with a straight face and full bars."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
