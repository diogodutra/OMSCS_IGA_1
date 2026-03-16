import pytest
from algo import algo

@pytest.mark.parametrize("input_data, expected_result", [
    ((3, [1, 1, 1, 2], [1, 1, 3, 3]), 1),
    ((5, [1, 1, 1, 2], [1, 1, 3, 3]), 1),
    ((6, [1, 1, 1, 2], [1, 1, 3, 3]), 2),
    ((4, [1, 1, 1, 2], []), 2),
    ((4, [1, 1, 1, 2], [3]), 2),
    ((5, [1, 1, 1, 2], [3]), 3),
])
def test_algo(input_data, expected_result):
    result = algo(*input_data)
    assert result == expected_result
