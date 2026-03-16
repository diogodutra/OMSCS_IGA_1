import pytest
from cs6515_woot_off import WootOff as algo

@pytest.mark.parametrize("input_data, expected_result", [
    (((1, 2, 3), (4, 9, 6), (2, 3, 5)), (44, [9, 13, 22])), # multiple city with varying capacities
    (((1, 2, 3), (4, 9, 6), (0,)), (0, [0,])), # zero capacity, zero profit
    (((1, 2, 3), (4, 9, 6), (88,)), (9*88//2, [9*88//2,])), # full with most valuable product
    (((10, 20, 30), (4, 9, 6), (0,)), (0, [0,])), # weights larger than capacity
    (((1, 2), (10, 15), (2,)), (20, [20,])), # higher price-ratio, but heavier (non-greedy)
    (((2, 2, 2), (5, 10, 2), (4, 4)), (40, [20, 20])), # all same weight, so pick the highest profit
    (((1, 5), (2, 11), (6,)), (13, [13,])) # if one product with weight one, then capacity always full
])
def test_algo(input_data, expected_result):
    result = algo(*input_data)
    assert result == expected_result
