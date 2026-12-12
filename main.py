import os

LINE = "Sorry I'm late — I rehearsed my apology in the mirror, gave myself a standing ovation, forgave me, and went back to bed."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
