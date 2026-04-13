import pytest

import app


@pytest.mark.parametrize(
    ("a", "b", "op", "expected"),
    [
        (2, 3, "Add", 5),
        (5, 2, "Subtract", 3),
        (1.5, 4, "Multiply", 6),
        (8, 2, "Divide", 4),
    ],
)
def test_calculate_success(a, b, op, expected):
    assert app.calculate(a, b, op) == expected


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        app.calculate(1, 0, "Divide")


def test_invalid_operation_raises():
    with pytest.raises(ValueError):
        app.calculate(1, 2, "Power")
