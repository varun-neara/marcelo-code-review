import unittest

from cell_reference import CellReference


class TestCellReference(unittest.TestCase):
    def test_cell_reference(self):
        # Test cases for cell references
        test_cases = [
            ("A1", (0, 0)),
            ("B2", (1, 1)),
            ("C3", (2, 2)),
            ("D4", (3, 3)),
            ("E5", (4, 4)),
            ("F6", (5, 5)),
            ("G7", (6, 6)),
            ("H8", (7, 7)),
            ("I9", (8, 8)),
            ("J10", (9, 9)),
            ("AA1", (0, 26)),
        ]

        for name, (row, col) in test_cases:
            with self.subTest(name=name):
                from_name = CellReference.from_name(name)
                from_coords = CellReference.from_coord(row, col)
                self.assertEqual(from_name, from_coords)
                self.assertEqual(from_name.row, row)
                self.assertEqual(from_name.col, col)
