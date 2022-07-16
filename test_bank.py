from bank import value


def test_20():
    assert value("HY NEWMAN") == 20
    assert value("HOW ?") == 20


def test_100():
    assert value("you're our favourate costumer") == 100
    assert value("Whats up?") == 100


def test_0():
    assert value("Hello Newman") == 0
    assert value("HelLo Newman") == 0
    assert value("HELLO Newman") == 0