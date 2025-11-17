import csv
import io
import unittest

from error import *

from spreadsheet import Spreadsheet


def make_csv_str(lines: list[str]) -> str:
    """Helper function to create a CSV string from a list of lines."""
    out = io.StringIO()
    writer = csv.writer(out)
    for line in lines:
        writer.writerow(line.split(","))
    return out.getvalue()


class TestSpreadsheet(unittest.TestCase):

    def test_example_spec(self):
        test = make_csv_str(
            [
                "10, 1 3 +, 2 3 -",
                "b1 b2 *, a1, b1 a2 / c1 +",
                "+, 1 2 3, c3",
            ]
        )
        expected = make_csv_str(
            [
                "10.0,4.0,-1.0",
                "40.0,10.0,-0.9",
                f"{ERROR},{ERROR},{ERROR}",
            ]
        )

        sheet = Spreadsheet.from_csv_string(test)
        sheet.evaluate()

        self.assertEqual(sheet.to_csv().strip(), expected.strip())
        

    def test_circular_direct(self):
        test = "a1"
        expected = ERROR

        sheet = Spreadsheet.from_csv_string(test)
        sheet.evaluate()

        self.assertEqual(sheet.to_csv().strip(), expected.strip())


    def test_simple_ref(self):
        test = make_csv_str(
            [
                "a2 5 +, a2 b2 -",
                "5 1 -, 3 a2 *",
                "5 1 -, 3 a3 *",
            ]
        )
        expected = make_csv_str(
            [
                "9.0,-8.0",
                "4.0,12.0",
                "4.0,12.0",
            ]
        )

        sheet = Spreadsheet.from_csv_string(test)
        sheet.evaluate()
        self.assertEqual(sheet.to_csv().strip(), expected.strip())


    def test_divide_by_zero(self):
        test = "1 0 /"
        expected = ERROR

        sheet = Spreadsheet.from_csv_string(test)
        sheet.evaluate()

        self.assertEqual(sheet.to_csv().strip(), expected.strip())
