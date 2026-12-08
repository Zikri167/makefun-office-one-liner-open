import os

ENTRY = "Someone wrote DO NOT TOUCH on their fridge lunch. Three of us touched it. It now just says PLEASE."


def main():
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
