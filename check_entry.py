# Local gate check: the entry must be one line of 1-140 characters.

from main import EXCUSE


def main():
    line = EXCUSE.strip()
    assert "\n" not in line, "excuse must be a single line"
    assert 1 <= len(line) <= 140, f"length {len(line)} outside 1-140 gate"
    assert line, "excuse must not be blank"
    print(f"OK: {len(line)} chars, single line, inside the gate")


if __name__ == "__main__":
    main()
