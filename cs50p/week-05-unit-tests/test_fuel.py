import pytest
from fuel import gauge, convert

def test_gauge():
    assert gauge(1) == 'E'
    assert gauge(0) == 'E'
    assert gauge(2) == '2%'
    assert gauge(99) == 'F'
    assert gauge(98) == '98%'

def test_convert_happy_values():
    assert convert('1/4') == 25
    assert convert('1/100') == 1


def test_convert_unhappy_values():
    with pytest.raises(ValueError):
        convert('10/4')

    with pytest.raises(ZeroDivisionError):
        convert('0/0')


@pytest.mark.parametrize(
    "fraction",
    ["-1/1", "1/-1", "-1/-1"],
)
def test_negative_fractions(fraction):
    with pytest.raises(ValueError):
        convert(fraction)