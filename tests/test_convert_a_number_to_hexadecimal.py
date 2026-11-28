import pytest

from src.convert_a_number_to_hexadecimal import Solution


@pytest.mark.parametrize(
    "num,expected",
    (
        (26, "1a"),
        (-1, "ffffffff"),
        (0, "0"),
    ),
)
def test_solution(num, expected):
    assert Solution().toHex(num) == expected
