import pytest
from bank import value

def test_value_integer():
    assert value('hello') == 0
    assert value('howdy') == 20
    assert value('test') == 100

def test_value_case_insensitivity():
    assert value('Hello') == 0
    assert value('Howdy') == 20
    assert value('Test') == 100