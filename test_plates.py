from plates import is_valid

def test_len():
    assert is_valid("CSP2020") == False
    assert is_valid("CS50") == True
    assert is_valid("C") == False

def test_num():
    assert is_valid("CSP05") == False
    assert is_valid("CS5000") == True
    assert is_valid("CS50P") == False

def test_char():
    assert is_valid("A500") == False
    assert is_valid("APPS") == True
    assert is_valid("500CP") == False

def test_punct():
    assert is_valid("PI3.14") == False
    assert is_valid("PS30!") == False
    assert is_valid("AS 300") == False
