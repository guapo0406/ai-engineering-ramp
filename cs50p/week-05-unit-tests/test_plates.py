import pytest
from plates import is_valid

def test_is_valid():
    assert is_valid('0hello') == False
    assert is_valid('h123') == False
    assert is_valid('hello') == True
    assert is_valid('helloworld') == False
    assert is_valid('he13o') == False
    assert is_valid('...') == False
    assert is_valid('hell.') == False
    assert is_valid('hell01') == False