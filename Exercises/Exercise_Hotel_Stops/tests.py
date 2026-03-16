import pytest
from algo import algo

@pytest.mark.parametrize("input_data, expected_result", [
    # ---------- Basic & Edge Cases ----------
    ((), 0),                    # No hotels: Penalty is 0 (or error depending on implementation)
    ((200,), 0),                 # One hotel exactly 200 miles away: (200-200)^2 = 0
    ((100,), 10000),             # One hotel, short distance: (200-100)^2 = 10000
    ((400,), 40000),             # One hotel, long distance: (200-400)^2 = 40000

    # ---------- Perfect Intervals ----------
    ((200, 400, 600), 0),        # Multiple hotels perfectly spaced 200 miles apart
    
    # ---------- Decision Logic (Greedy vs DP) ----------
    ((190, 210), 100),           # Best to stop at 210 ((200-210)^2=100) than 190 ((200-190)^2=100) 
                                 # and then to the end. (Assuming end is at last hotel)
    
    ((100, 300, 400), 20000),    # Optimal: stop at 100, then 300, then 400.
                                 # (200-100)^2 + (200-200)^2 + (200-100)^2 = 10k + 0 + 10k = 20k
    
    # ---------- Long Stretches ----------
    ((50, 100, 150, 500), 25000),  # Huge gap between 150 and 500. 
                                   # Best path: 150 -> 500

    # ---------- Tight Clustering ----------
    ((180, 190, 200, 210, 220), 400), # Many options, but stopping at 200 is perfect.

    # ---------- Real World Scenario ----------
    ((150, 380, 450, 620), 5000),
])
def test_algo(input_data, expected_result):
    """
    Tests the Hotel Stops penalty minimization.
    The penalty is calculated as (200 - distance_traveled_that_day)^2.
    """
    result = algo(input_data)
    assert result == expected_result