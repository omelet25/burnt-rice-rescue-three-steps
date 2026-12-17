"""Write a three-step rescue for rice with a scorched bottom."""

STEPS = (
    "1. Turn off the heat, move the pot off the burner, "
    "and do not stir.",
    "2. Spoon clean top rice into a fresh bowl, leaving "
    "a thin burnt-smelling layer unscraped.",
    "3. Let steam escape briefly, cover with a clean "
    "towel and lid, fluff gently, and serve warm.",
)


def main() -> None:
    text = "\n".join(STEPS) + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
