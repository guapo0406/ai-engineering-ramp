import pytest
from twttr import shorten

import sys

def test_upperCase():
    assert shorten("UPPER") == "PPR"
    assert shorten("UER") == "R"

def test_lowerCase():
    assert shorten("lower") == "lwr"
    assert shorten("er") == 'r'

def test_mixedCase():
    assert shorten("Lower") == "Lwr"
    assert shorten("LoWer") == "LWr"


def test_hasNumbers():
    assert shorten("test2") == "tst2"

def test_has_punc():
    assert shorten("test..") == "tst.."

# sys.exit(1)