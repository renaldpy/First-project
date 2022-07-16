from bank import value

def main():
    test_20()
    test_100()
    test_0()

def test_20():
    assert value("HY Newman") == '$20'
    assert value("HOW ARE YOU ?") == '$20'


def test_100():
    assert value("very nice") == '$100'
    assert value("whats up?") == '$100'


def test_0():
    assert value("Hello Newman") == '$0'
    assert value("HelLo Newman") == '$0'
    assert value("HELLO Newman") == '$0'

if __name__ == "__main__":
    main()