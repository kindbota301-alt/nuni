import pytest

from order import total


@pytest.mark.parametrize(
    ("price", "quantity", "discount", "expected"),
    [(100, 3, 0, 300), (100, 2, 10, 180), (101, 1, 50, 50),
     (99, 0, 10, 0), (99, 2, 100, 0)],
)
def test_total(price, quantity, discount, expected):
    assert total(price, quantity, discount) == expected


@pytest.mark.parametrize(
    "args",
    [(-1, 2, 0), (1, -2, 0), (1, 2, -1), (1, 2, 101)],
)
def test_invalid_values(args):
    with pytest.raises(ValueError):
        total(*args)
