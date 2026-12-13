import os

LINE = 'Hello World deserved a red carpet; I built it an entire airport.'


def entry_line():
    return LINE


def main():
    """Write the Hello World excuse where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(entry_line())


if __name__ == "__main__":
    main()
