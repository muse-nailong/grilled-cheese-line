ENTRY = "Butter sourdough outside, mayo inside; layer sharp cheddar and Gruyère, griddle low 3 minutes a side, press once, rest 60 seconds—crisp shell, molten pull."


def main():
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 200
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
