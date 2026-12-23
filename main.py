"""One word for my Wi-Fi speed right now, plus a note of eight words."""

import os

WORD = "Glacial"
NOTE = "A glacier just overtook my download, waving."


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
