"""One word for my Wi-Fi speed right now, plus a note of eight words."""

import os

# "Glacial" was too expected; a speed so slow it needs carbon dating
# lands faster, and the note pins the delay to a specific day.
WORD = "Archaeological"
NOTE = "My video call is still buffering last Tuesday."


def main():
    text = f"{WORD}. {NOTE}"
    assert len(text) <= 180
    assert len(NOTE.split()) <= 8
    assert len(NOTE) <= 100
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
