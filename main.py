import os

# One honest text to the boss after waking up two hours late.
ENTRY = "Sorry boss, I dreamed I was already at work, so my brain clocked in without me. Woke up two hours late; logging on now."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
