import math
import re
from typing import Sequence, Union, Optional, Callable

from cell_reference import CellReference
from error import *


OPERATORS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
}

CELL_REF_REGEX = re.compile(r"^[A-Za-z]+[0-9]+$")


def try_parse_float(val: str) -> Optional[float]:
    # TODO: handle trailing characters
    try:
        return float(val)
    except ValueError:
        return None


def try_parse_cell_reference(val: str) -> Optional[CellReference]:
    if CELL_REF_REGEX.match(val):
        return CellReference.from_name(val)
    return None


def evaluate_postfix_expression(
    tokens: Sequence[str]
) -> Union[float, str]:
    """Evaluates a postfix expression.

    Args:
        tokens (Sequence[str]): The postfix expression as a sequence of tokens.

    Returns:
        Union[float, str]: The result of the evaluation or an error string.
    """
    stack = []

    for token in tokens:
        op = OPERATORS.get(token)
        if op is not None:
            if len(stack) < 2:
                return ERROR
            b = stack.pop()
            a = stack.pop()
            try:
                result = op(a, b)
            except ZeroDivisionError:
                return ERROR
            stack.append(result)
        elif (float_val := try_parse_float(token)) is not None:
            stack.append(float_val)
        else:
            # unexpected input
            return ERROR

    return stack.pop() if len(stack) == 1 else ERROR
