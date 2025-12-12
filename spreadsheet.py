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
    raw_cells: list[list[str]]
    evaluated_cells: list[list[Union[float, str, None]]]

    def __init__(self, raw_cells: list[list[str]]):
        self.raw_cells = raw_cells
        self.evaluated_cells = [[None] * len(row) for row in self.raw_cells]

    @staticmethod
    def from_file(file_path: str):
        """Creates a Spreadsheet from a CSV file."""
        raw_cells = []
        with open(file_path, "r", newline="") as f:
            reader = csv.reader(f)
            for row in reader:
                raw_cells.append(row)
        return Spreadsheet(raw_cells)

    @staticmethod
    def from_csv_string(csv_string: str):
        """Creates a Spreadsheet from a CSV string."""
        raw_cells = []
        reader = csv.reader(io.StringIO(csv_string))
        for row in reader:
            raw_cells.append(row)
        return Spreadsheet(raw_cells)

    def to_csv(self):
        out = io.StringIO()
        writer = csv.writer(out)
        for row in self.evaluated_cells:
            writer.writerow([str(cell) for cell in row])
        return out.getvalue()

    def evaluate(self):
        """Evaluates all cells in the spreadsheet."""
        for i, row in enumerate(self.raw_cells):
            for j, cell in enumerate(row):
                self.evaluate_cell(CellReference.from_coord(i, j), set())

    def evaluate_cell(self, cell_ref: CellReference, evaluation_path: set[CellReference]) -> Union[float, str]:
        if cell_ref in evaluation_path:
            return ERROR

        if (evaluated_cell := self._get_cell_result(cell_ref)) is not None:
            return evaluated_cell

        cell_contents = self._get_cell_raw_contents(cell_ref)
        tokens = WHITESPACE.split(cell_contents.strip())

        result = evaluate_postfix_expression(tokens, lambda ref: self.evaluate_cell(ref, evaluation_path.union({cell_ref})))
        self.evaluated_cells[cell_ref.row][cell_ref.col] = result

        return result

    def _get_cell_raw_contents(self, cell_ref: CellReference) -> str:
        return self.raw_cells[cell_ref.row][cell_ref.col]

    def _get_cell_result(self, cell_ref: CellReference) -> Union[float, str, None]:
        return self.evaluated_cells[cell_ref.row][cell_ref.col]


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
