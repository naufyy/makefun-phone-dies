import os

TEXT = "At 1%, I typed my goodbye text one letter per second, and the phone died after 'I love y' \u2014 so my last words are technically a typo."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
