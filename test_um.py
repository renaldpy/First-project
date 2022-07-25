from um import um

def test_input():
    assert um('album') == 0
    assert um('sum ') == 0

def test_nospace():
    assert um('um') == 1
    assert um('um, can i... um... help?') == 2

def test_space():
    assert um(' um ') == 1

def test_case():
    assert um('Um, how you doin') == 1
    assert um('umm.. UM.. whats um up?') == 2
