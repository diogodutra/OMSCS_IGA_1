import pytest
from algo import algo

@pytest.mark.parametrize("input_data, expected_result", [
    (("BCDBCDA", "ABECBAB"), 4),
    (("BCDBCDA", "ABECBA"), 4),
    
    # Empty string cases
    (("", ""), 0),           # Both strings empty
    (("", "ABC"), 0),        # One string empty
    (("ABC", ""), 0),        # Other string empty
    
    # No common characters
    (("ABC", "DEF"), 0),     # Disjoint sets of characters
    
    # Identical strings
    (("PYTHON", "PYTHON"), 6),
    
    # One string is a substring of the other
    (("ABC", "ABCDEFG"), 3),
    
    # Single character overlap
    (("A", "BAAAA"), 1),
    
    # Repeating characters with multiple possibilities
    (("AAAAA", "AAA"), 3),
    
    # Different lengths and scattered matches
    (("AGGTAB", "GXTXAYB"), 4), # LCS is "GTAB"
])
def test_algo(input_data, expected_result):
    result = algo(*input_data)
    assert result == expected_result