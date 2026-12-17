"""The one reply that ends any group-chat argument, <=25 words."""
import os

ENTRY = (
    "Official ruling: whoever sends the next message has volunteered to "
    "host, cook, and pay \u2014 argument adjourned, screenshots deleted."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
