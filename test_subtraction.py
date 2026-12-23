from subtraction import subtract

def test_subtract():
    assert subtract(5, 3) == 2

def test_subtract_zero():
    assert subtract(5, 0) == 5

def test_subtract_negative():
    assert subtract(-2, -2) == 0
