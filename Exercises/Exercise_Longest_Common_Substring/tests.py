import pytest
from algo import algo

@pytest.mark.parametrize("input_data, expected_result", [
    (("ABECDAG", "BCDABEG"), 3),
])
def test_algo(input_data, expected_result):
    result = algo(*input_data)
    assert result == expected_result