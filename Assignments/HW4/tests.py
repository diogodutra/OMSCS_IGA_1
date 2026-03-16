import pytest
from cs6515_kth_quantiles import KthQuantiles as algo

sorted_1_to_16 = list(range(1, 17))
@pytest.mark.parametrize("input_data, expected_result", [
    # --- Base Cases ---
    (([1, 2, 3, 4], 2), [2]),
    (([1, 2, 3, 4, 5, 6, 7, 8], 4,), [2, 4, 6]),

    # --- Cases where n=16 ---
    ((sorted_1_to_16, 2), [8]),
    ((sorted_1_to_16, 4), [4, 8, 12]),
    ((sorted_1_to_16, 8), [2, 4, 6, 8, 10, 12, 14]),

    # --- Unsorted ---
    (([8, 7, 6, 5, 4, 3, 2, 1], 2), [4]),

    # --- Duplicates ---
    (([2, 2, 4, 4, 6, 6, 8, 8], 4), [2, 4, 6]),
    
    # --- Extremes ---
    # Every element except the last one is a divider
    ((sorted_1_to_16, 16), [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]),
    # --- k > len(S) ---
    ((sorted_1_to_16, 17), sorted_1_to_16),
])
def test_algo_power_of_2(input_data, expected_result):
    S, k = input_data    
    result = algo(list(S), k) 
    assert result == expected_result

def test_large_power_of_2():
    """Test n=1024, k=64"""
    n = 1024
    k = 64
    S = list(range(1, n + 1))
    result = algo(S, k)
    
    assert len(result) == k - 1
    # The j-th divider should be at value (n/k) * j
    step = n // k
    expected = [step * i for i in range(1, k)]
    assert result == expected