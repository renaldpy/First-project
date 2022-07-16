from twttr import shorten

def main():
    test_cap()
    test_lower
    test_title()
    test_alpnum()

def test_cap():
    assert shorten("TWTTTER") == "TWTTR"
    assert shorten("PYTHON") == "PYTHN"

def test_lower():
    assert shorten("twitter") == "twttr"
    assert shorten("computer science") == "cmptr scnc"

def test_title():
    assert shorten("Whats Cracking?") == "Whts Crckng?"
    assert shorten("Computer Science") == "Cmptr Scnc"

def test_alpnum():
    assert shorten("CS50") == "CS50"
    assert shorten("Python 3.9 Docs") == "Pythn 3.9 Dcs"


if __name__ == "__main__":
    main()