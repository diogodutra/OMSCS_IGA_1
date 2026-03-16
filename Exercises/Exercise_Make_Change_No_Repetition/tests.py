import pytest
from algo import algo

@pytest.mark.parametrize("input_data, expected_result", [
    # Basic achievable case
    (([1, 5, 10, 20], 16), True),     # 10 + 5 + 1

    # Basic non-achievable case
    (([1, 5, 10, 20], 40), False),    # cannot use 20 twice

    # Single coin, exact match
    (([7], 7), True),

    # Single coin, no match
    (([7], 5), False),

    # Empty denominations
    (([], 10), False),

    # Target value zero (always achievable)
    (([1, 2, 3], 0), True),

    # Empty denominations, zero target
    (([], 0), True),

    # Duplicate denominations (each instance usable once)
    (([5, 5, 10], 15), True),         # 10 + 5

    # Duplicate denominations, not enough value
    (([5, 5, 10], 30), False),        # cannot use both 5s and 10 twice

    # Duplicate denominations, not enough value
    (([5, 5, 10], 20), True),        # cannot use both 5s and 10 twice

    # Order independence
    (([10, 1, 5], 6), True),          # 5 + 1

    # Large target, no solution
    (([3, 7, 11], 20), False),

    # Large target, exact subset
    (([3, 7, 11], 21), True),         # 3 + 7 + 11
])
def test_algo(input_data, expected_result):
    result = algo(*input_data)
    assert result == expected_result
