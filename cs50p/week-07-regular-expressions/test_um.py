import pytest
from um import count

def test_um_count():
    assert count("hello um world") == 1
    assert count("hello world") == 0
    assert count("helloum world") == 0
    assert count("hello um world um") ==2

def test_um_count2():
    assert count("hello, um, world") == 1
    assert count("helloum um...") == 1
    assert count("um...") == 1
    assert count("...um...") ==1

def test_um_count3():
    assert count("..um..um..um") == 3
    assert count("um UM um, ,UM...") == 4