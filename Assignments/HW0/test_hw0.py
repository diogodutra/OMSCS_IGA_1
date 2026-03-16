import unittest

from cs6515_hw0 import HW0


class TestHW0(unittest.TestCase):

    # ---------- Base cases ----------

    def test_single_element(self):
        size, result = HW0((1,))
        self.assertEqual(size, 1)
        self.assertEqual(result, [0])

    def test_strictly_increasing(self):
        size, result = HW0((1, 2, 3, 4))
        self.assertEqual(size, 4)
        self.assertEqual(result, [0, 1, 2, 3])

    def test_empty_input(self):
        # Decide whether you want to support this.
        # If not supported, replace with assertRaises.
        size, result = HW0(())
        self.assertEqual(size, 0)
        self.assertEqual(result, [])

    # ---------- Degenerate sequences ----------

    def test_strictly_decreasing(self):
        size, result = HW0((5, 4, 3, 2, 1))
        self.assertEqual(size, 1)
        self.assertEqual(result, [0])

    def test_all_equal_elements(self):
        size, result = HW0((2, 2, 2, 2))
        self.assertEqual(size, 1)
        self.assertEqual(result, [0])

    # ---------- Negative values ----------

    def test_all_negative(self):
        size, result = HW0((-5, -4, -3, -2))
        self.assertEqual(size, 4)
        self.assertEqual(result, [0, 1, 2, 3])

    def test_mixed_negative_positive(self):
        size, result = HW0((-1, 3, 4, -2, 0, 5))
        # One LIS: [-1, 3, 4, 5]
        self.assertEqual(size, 4)
        self.assertEqual(result, [0, 1, 2, 5])

    # ---------- Multiple LIS possibilities ----------

    def test_multiple_valid_lis(self):
        size, result = HW0((1, 3, 2, 4))
        # Valid LIS options exist, but this is the one your code finds
        self.assertEqual(size, 3)
        self.assertEqual(result, [0, 1, 3])

    def test_another_multiple_lis(self):
        size, result = HW0((3, 1, 2, 4))
        self.assertEqual(size, 3)
        self.assertEqual(result, [1, 2, 3])

    # ---------- Patterned inputs ----------

    def test_alternating_up_down(self):
        size, result = HW0((1, 3, 2, 4, 3, 5))
        self.assertEqual(size, 4)
        self.assertEqual(result, [0, 1, 3, 5])

    def test_lis_ends_early(self):
        size, result = HW0((1, 2, 3, 0))
        self.assertEqual(size, 3)
        self.assertEqual(result, [0, 1, 2])

    # ---------- Provided lecture case ----------

    def test_lecture_case(self):
        size, result = HW0((5, 7, 4, -3, 9, 1, 10, 4, 5, 8, 9, 3))
        indices_LIS = [3, 5, 7, 8, 9, 10]  # [-3, 1, 4, 5, 8, 9]
        self.assertEqual(size, len(indices_LIS))
        self.assertEqual(result, indices_LIS)


if __name__ == "__main__":
    unittest.main()
