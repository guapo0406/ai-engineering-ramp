from jar import Jar
import pytest

def test_init():
    with pytest.raises(ValueError):
        jar = Jar(-1)

    jar = Jar()
    assert jar.size == 0



def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar(1)
    with pytest.raises(ValueError):
        jar.deposit(10)
        jar.deposit(-1)

    jar.deposit(1)
    assert jar.size == 1


def test_withdraw():
    jar = Jar(3)
    with pytest.raises(ValueError):
        jar.withdraw(10)
        jar.withdraw(-1)