import os

ENTRY = "Update: Mum read all 214 messages, booked the restaurant none of you picked, and put the deposit on the loudest person's card."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
