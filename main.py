import os

LINE = "My 400 config lines are hello world's witness protection: one greeting, 399 decoys, zero forwarding address for blame."


def main():
    # Gate: one line, 1-300 UTF-8 characters in /output/entry.txt.
    assert "\n" not in LINE and 1 <= len(LINE) <= 300
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
