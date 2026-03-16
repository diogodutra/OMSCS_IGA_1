import pytest
from algo import algo

inf = float('inf')
X = [2, 3, 7, 8, 9, 10, 20, 22, inf]
@pytest.mark.parametrize("input_data, expected_result", [
    (([1, 1, 1, 2, 3, 4, 5, 6],), None),
    (([1, 1, 1, 2, 1, 1, 3, 3],), 1),
    (([1, 1, 1, 1, 3, 3, 3, 3],), None),
    (([1, 1, 1, 1, 1, 3, 3, 3],), 1),
])
def test_algo(input_data, expected_result):
    result = algo(*input_data)
    assert result == expected_result
