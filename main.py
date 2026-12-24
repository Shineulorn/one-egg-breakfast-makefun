"""One egg, upgraded breakfast — entry."""

# Chili crisp brings the lace, heat and sauce in one spoon.
ENTRY = "Fry one egg in chili crisp until the edges lace and blister, then spoon the warm oil over the yolk and slide it onto toast."


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert len(ENTRY) <= 180, "entry must stay within 180 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
