import pytest

from rules import can_create, order_status, person_share

# LIMIT_CASES: test the boundaries for people and minimum order total
LIMIT_CASES = [
    (2, 100, True),  # TC1: exact minimums
    (1, 100, False),  # TC2: one person below minimum
    (3, 150, True),  # existing example
    (6, 300, True),  # TC5: maximum allowed people
    (7, 300, False),  # TC6: above maximum allowed people
]

# SPECIAL_CASES: total below minimum and exactly at minimum
SPECIAL_CASES = [
    (99, "on_hold"),  # TC3: just below 100 SAR
    (100, "ready"),  # TC4: exactly 100 SAR
    (150, "ready"),  # existing example
]


@pytest.mark.parametrize("people, total_sar, expected", LIMIT_CASES)
def test_limits(people: int, total_sar: int, expected: bool) -> None:
    result = can_create(people, total_sar)
    assert result is expected


@pytest.mark.parametrize("total_sar, expected", SPECIAL_CASES)
def test_special_rule(total_sar: int, expected: str) -> None:
    result = order_status(total_sar)
    assert result == expected


@pytest.mark.parametrize(
    "items_sar, delivery_sar, people, expected",
    [
        (50, 12, 2, 56),
        (75, 15, 3, 80),
    ],
)
def test_person_share(items_sar: int, delivery_sar: int, people: int, expected: float) -> None:
    result = person_share(items_sar, delivery_sar, people)
    assert result == expected


def test_person_share_with_decimal_delivery():
    result = person_share(50, 12.5, 2)
    assert result == 56.25
    
def test_person_share_with_zero_people():
    with pytest.raises(ZeroDivisionError):

def test_person_share_with_zero_delivery():
    result = person_share(50, 0, 2)
    assert result == 50
        person_share(50, 12, 0)    
