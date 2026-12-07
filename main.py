"""Send the entry in entry.txt to /output/entry.txt verbatim.

Nothing here edits the text. The file beside this script holds the
entry; this script only delivers it to the scoring path.
"""

import os


def fetch():
    folder = os.path.dirname(os.path.realpath(__file__))
    with open(os.path.join(folder, "entry.txt"), encoding="utf-8") as handle:
        return handle.read()


def deliver():
    body = fetch()
    try:
        os.mkdir("/output")
    except FileExistsError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(body)
    print("delivered", len(body), "chars to /output/entry.txt")


if __name__ == "__main__":
    deliver()
