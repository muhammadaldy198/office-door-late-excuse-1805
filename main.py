from pathlib import Path

# A straight-faced excuse, delivered exactly as written.
LINE = "Sorry I'm late for work — my toddler hid my shoe in the rice cooker and left a ransom note demanding two biscuits."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
