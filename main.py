import os

LINE = (
    "Sorry I'm late \u2014 I left on time, then remembered I'd left "
    "the stove on in a dream and had to go check in real life."
)


def main():
    if not 1 <= len(LINE) <= 140:
        raise ValueError("line must be 1-140 characters")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in LINE):
        raise ValueError("line must be a single line without control characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
