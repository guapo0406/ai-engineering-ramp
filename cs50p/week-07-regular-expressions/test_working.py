import pytest
from working import convert

def test_convert():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9:00 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9:59 AM to 5:30 PM") == "09:59 to 17:30"
    assert convert("12 AM to 5 PM") == "00:00 to 17:00"
    assert convert("12 AM to 12 PM") == "00:00 to 12:00"

def test_convert_unhappy():
    with pytest.raises(ValueError):
        convert("9 AM 5 PM")

    with pytest.raises(ValueError):
        convert("13 AM to 5 PM")
        convert("10 AM to 50 PM")
        convert("10:65 AM to 5 PM")
        convert("1 AM to 5:65 PM")
        