import pytest
from numb3rs import validate


def test_valid_ip():
    assert(validate("127.0.0.1"))
    assert(validate("0.0.0.0"))
    assert(validate("255.255.255.255"))
    assert(validate("199.199.199.199"))

def test_invalid():
    assert not validate("256.0.0.0")
    assert not validate("0.256.0.0")
    assert not validate("0.0.256.0")
    assert not validate("0.0.0.256")



    assert not validate("a")
    assert not validate("000.001.010.100")
    assert not validate("1.1.10.001")

    with pytest.raises(TypeError) as error:
        validate(1)
    assert "expected string" in str(error.value)