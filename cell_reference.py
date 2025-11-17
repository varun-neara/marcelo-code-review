import re
from dataclasses import dataclass
from typing import Union

NAME_REGEX = re.compile(r"([A-Za-z]+)(\d+)")


def get_column_letter(col: int) -> str:
    """Converts a column index to an Excel-style column letter."""
    if col < 0:
        raise ValueError("Column index must be non-negative")
    letters = []
    while col >= 0:
        letters.append(chr(col % 26 + ord("A")))
        col = col // 26 - 1
    return "".join(reversed(letters))


@dataclass(frozen=True)
class CellReference:
    row: int
    col: int
    name: str

    @staticmethod
    def from_coord(row: int, col: int) -> "CellReference":
        """Creates a CellReference from row and column indices."""
        return CellReference(
            row=row, col=col, name=f"{get_column_letter(col)}{row + 1}"
        )

    @staticmethod
    def from_name(name: str) -> Union["CellReference", None]:
        """Creates a CellReference from a cell name (e.g., 'A1', or 'AA2')."""
        match = re.match(NAME_REGEX, name)
        if len(match.groups()) != 2:
            raise ValueError(f"Invalid cell name: {name}")

        col_str = match.group(1)
        row_str = match.group(2)
        col = 0
        for c in col_str.upper():
            col = col * 26 + ord(c) - ord("A") + 1

        col -= 1
        row = int(row_str) - 1
        return CellReference(row=row, col=col, name=name)
