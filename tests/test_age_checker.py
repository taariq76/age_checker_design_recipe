import pytest

from lib.age_checker import *

def test_returns_wrong_format():
    with pytest.raises(Exception) as e:
        check_age("26-02-2007")
    error_message = str(e.value)
    assert error_message == "Wrong format!"