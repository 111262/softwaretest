"""
pip install pytest==6.2.5
"""
def add(a, b):
    return a + b
class TestAdd:
    def test_add(self, result=5):
        assert result == add(2, 3)
