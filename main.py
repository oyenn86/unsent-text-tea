"""One Sentence: The Text Message You Wish You Had Sent.

Writes the single unsent text message to /output/entry.txt.
The line went through a few drafts: an early version ended with
"drink the second one cold", which felt anonymous; "drinking yours
cold" made it a message to one particular person, and "every
morning" turned a single slip into a habit that never broke.
"""

import os

MESSAGE = (
    "I still make two cups of tea every morning and end up drinking "
    "yours cold, so yeah, I miss you more than I ever said."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")
    print(MESSAGE)


if __name__ == "__main__":
    main()
