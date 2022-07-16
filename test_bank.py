from bank import value

def main():
    test_upper()
    test_lower()
    test_space()

def test_upper():
    assert value("HELLO") == "$0"
    assert value("HI") == "$20"
    assert value("WHAT'S UP?") == "$100"

def test_lower():
    assert value("hello") == "$0"
    assert value("hi") == "$20"
    assert value("whats up?") == "$100"

def test_space():
    assert value("   hello      ") == "$0"
    assert value("   hi   ") == "$20"
    assert value("     whats up?      ") == "$100"


if __name__ == "__main__":
    main()