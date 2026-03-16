import pytest
from algo import algo

@pytest.mark.parametrize("input_data, expected_result", [
    # ---------- Basic & Provided Case ----------
    # k=20, Distances: 10, 140, 150, 165 | Profits: 10, 5, 20, 50
    # Option 1: 10, 140, 165 (10 + 5 + 50 = 65)
    # Option 2: 10, 150 (10 + 20 = 30)
    ((20, (10, 140, 150, 165), (10, 5, 20, 50)), 65),

    # ---------- Edge Cases ----------
    ((10, (), ()), 0),                           # Empty input
    ((5, (10,), (100,)), 100),                  # Single location
    ((100, (10, 20, 30), (50, 60, 70)), 70),    # All locations too close (must pick max profit)
    
    # ---------- Spacing Constraints ----------
    # k=10, Distances are exactly 10 miles apart. 
    # Can pick all: 10, 20, 30. Total = 10+10+10=30
    ((10, (10, 20, 30), (10, 10, 10)), 30),
    
    # k=11, Distances are 10 miles apart.
    # Cannot pick adjacent. Pick index 0 and 2. Total = 20
    ((11, (10, 20, 30), (10, 10, 10)), 20),

    # ---------- Profit Logic ----------
    # High profit at start vs even higher profit later that blocks others
    # k=50, Locs: 10, 20, 60. Profits: 100, 10, 100.
    # Can't pick (10 and 20). Best is (10 and 60) = 200.
    ((50, (10, 20, 60), (100, 10, 100)), 200),

    # ---------- Large Gap Case ----------
    # Huge distance gap between 10 and 1000.
    ((100, (10, 1000), (50, 50)), 100),

    # ---------- Dense Clustering ----------
    # Many options, k=5. Distances: 1, 2, 3, 4, 5, 6, 7, 8
    # Best to pick 1, 6 or 2, 7 etc.
    ((5, (1, 2, 3, 4, 5, 6, 7, 8), (10, 10, 10, 10, 10, 10, 10, 10)), 20),
])
def test_algo(input_data, expected_result):
    """
    Tests Yuckdonald's profit maximization.
    input_data: (k, distances_tuple, profits_tuple)
    """
    k, distances, profits = input_data
    result = algo(k, distances, profits)
    assert result == expected_result