import os

LINE = (
    "bad news: i ate your left shoe at 9:12. good news: i spared "
    "the right one, so you still have a pair if you hop."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
