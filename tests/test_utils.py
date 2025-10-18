import math
import pytest
from src import utils


def test_add_varargs_and_iterable():
    assert utils.add(1, 2, 3) == 6
    assert utils.add([1, 2, 3, 4]) == 10


def test_subtract_chain():
    assert utils.subtract(10, 3, 2) == 5
    assert utils.subtract([10, 3, 2]) == 5
    assert utils.subtract() == 0


def test_multiply_basics():
    assert utils.multiply(2, 5) == 10
    assert utils.multiply([2, 3, 4]) == 24


def test_divide_chain():
    assert utils.divide(100, 5, 2) == 10
    assert math.isclose(utils.divide([100, 4]), 25)


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        utils.divide(1, 0)
