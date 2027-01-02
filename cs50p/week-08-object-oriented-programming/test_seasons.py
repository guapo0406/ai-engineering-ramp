import pytest
import datetime
from seasons import get_birthdate

def test_input_validation():
    with pytest.raises(ValueError) as err:
        get_birthdate('my-birth-date')
        assert err.value == "Not a valid date"
        get_birthdate('2027')
        assert err.value == 'Not a valid date'
        futuredate = datetime.date.today() + datetime.timedelta(hours=24)
        get_birthdate(str(futuredate))
        assert err.value == "Future date not allowed."
