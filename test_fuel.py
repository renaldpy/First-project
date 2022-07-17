from fuel import gauge, convert
import pytest

def main():
    test_perc()
    test_char()
    test_error()

def test_perc():
    assert gauge(convert("1000/4000")) == "25%"
    assert gauge(convert("4000/8000")) == "50%"
    assert gauge(convert("3000/4000")) == "75%"

def test_char():
    assert gauge(convert("4000/4000")) == "F"
    assert gauge(convert("3999/4000")) == "F"
    assert gauge(convert("0/4000")) == "E"
    assert gauge(convert("1/4000")) == "E"

def test_error():
    with pytest.raises(ZeroDivisionError):
        convert("43143214/0")
    with pytest.raises(ValueError):
        convert("dog/cat")

if __name__ == "__main__":
    main()
