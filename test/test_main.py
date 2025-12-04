from src.main import suma, resta

def test_suma():
    from src.main import suma
    assert suma(3, 2) == 5
    
def test_resta():
    from src.main import resta
    assert resta(5, 2) == 3