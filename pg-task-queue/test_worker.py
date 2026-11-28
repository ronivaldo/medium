import pytest
from worker import process

def test_process():
    assert process({'number': 7, 'seconds': 0}) == {'square':49}

def test_failure():
    with pytest.raises(ValueError): process({'number':1,'seconds':0,'fail':True})
