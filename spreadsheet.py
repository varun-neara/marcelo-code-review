import argparse
import csv
import io
import re
from typing import Union

from cell_reference import CellReference
from error import *
from postfix_evaluation import evaluate_postfix_expression

WHITESPACE = re.compile(r"\s+")


class Spreadsheet:

    @staticmethod
    def from_csv_string(csv_string: str):
        """Creates a Spreadsheet from a CSV string."""
        pass

    def to_csv(self):
        pass

    def evaluate(self):
        """Evaluates all cells in the spreadsheet."""
        pass


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=str, help="Input CSV file path")

    args = parser.parse_args()
    input_file = args.input

    sheet = Spreadsheet.from_file(input_file)
    sheet.evaluate()
    print(sheet.to_csv())


if __name__ == "__main__":
    main()
