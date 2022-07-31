from jar import Jar
import pytest

def test_init():
    jar = Jar(11)
    assert str(jar) == ''

def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar(11)
    assert jar.deposit(11) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"
    with pytest.raises(ValueError):
        jar.deposit(1)


def test_withdraw():
    jar = Jar(11)
    jar.depost(11)
    assert jar.withdraw(2) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪"
    with pytest.raises(ValueError):
        jar.withdraw(10)