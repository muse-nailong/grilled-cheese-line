ENTRY = "Butter the sourdough outside, mayo inside; sharp cheddar and Gruyère, low griddle 3 minutes a side, press once, rest 60 seconds—glass-crisp shell, molten pull."


def main():
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 200
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
