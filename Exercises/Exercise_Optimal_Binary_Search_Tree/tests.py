import pytest
from algo import algo

@pytest.mark.parametrize("input_data, expected_result", [
    # Basic achievable case
    # (([1, 5, 10, 20], 16), True),     # 10 + 5 + 1
    ([.05, .4, .08, .04, .1, .1, .23], 2.18)
])
def test_algo(input_data, expected_result):
    result = algo(*input_data)
    assert result == expected_result
