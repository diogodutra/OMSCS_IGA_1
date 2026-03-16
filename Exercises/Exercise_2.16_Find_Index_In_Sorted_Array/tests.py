import pytest
from algo import algo

inf = float('inf')
X = [2, 3, 7, 8, 9, 10, 20, 22, inf]
@pytest.mark.parametrize("input_data, expected_result", [
    ((X, 2), 0),
    ((X, 3), 1),
    ((X, 7), 2),
    ((X, 8), 3),
    ((X, 9), 4),
    ((X, 10), 5),
    ((X, 20), 6),
    ((X, 1), -1),
    ((X, 5), -1),
    ((X, 15), -1),
    ((X, 21), -1),
    ((X, inf), -1),
    (([], 5), -1),
    (([5], 5), 0),
    (([1], 5), -1),
    (([1, 5], 5), 1),
])
def test_algo(input_data, expected_result):
    result = algo(*input_data)
    assert result == expected_result
