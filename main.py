import os

LINE = (
    "I'm at 3% because you watched 47 '5 a.m. routine' videos "
    "at 1 a.m. instead of sleeping or charging either of us."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert len(LINE.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
