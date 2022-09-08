from seasons import format_check
import pytest

def test_format():
     with pytest.raises(TypeError):
         format_check(12-5-2020) == 'Invalid date'